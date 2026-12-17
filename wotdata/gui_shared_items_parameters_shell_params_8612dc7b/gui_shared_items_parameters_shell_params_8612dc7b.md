# gui.shared.items_parameters.shell_params runtime API

- Module: gui.shared.items_parameters.shell_params
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:23Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.shell_params

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AUTOCANNON_SHOT_DISTANCE", 
    "AVG_DAMAGE_PER_SECOND", 
    "BASE_SHELL_PARAMETERS", 
    "CRITICAL_HIT_CHANCE", 
    "CompatibleParams", 
    "CriticalHitChanceType", 
    "DAMAGE_PROP_NAME", 
    "EPSILON", 
    "IntEnum", 
    "MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS", 
    "NORMALIZATION_ANGLE", 
    "NO_DATA", 
    "OrderedDict", 
    "PENETRATION_LOSS", 
    "PIERCING_DISTANCES", 
    "PIERCING_POWER_PROP_NAME", 
    "ParamsDictProxy", 
    "RICOCHET_ANGLE", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_MECHANIC_ADDITIONAL_PARAMETERS", 
    "SHELL_TYPES", 
    "ShellParams", 
    "VehicleMechanicKeys", 
    "_SHELL_KINDS", 
    "_average", 
    "_isDifferentValues", 
    "absolute_import", 
    "calcShellParams", 
    "computePiercingPowerAtDist", 
    "division", 
    "getBasicShell", 
    "getBustleFeedDamage", 
    "getMechanicParameters", 
    "getShellCalibrationDamage", 
    "getShellCalibrationPiercingPower", 
    "getShellDescriptors", 
    "getShellImpactParams", 
    "isBustleFeedShotGun", 
    "isShellCalibration", 
    "isStunParamVisible", 
    "iteritems", 
    "math", 
    "old_div", 
    "round_py2_style", 
    "round_py2_style_int", 
    "typing", 
    "vehicles"
  ]
}

### gui.shared.items_parameters.shell_params.AUTOCANNON_SHOT_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.shell_params.AVG_DAMAGE_PER_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.shell_params.CRITICAL_HIT_CHANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.shell_params.CompatibleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getCompatible", 
    "compatibles"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

### gui.shared.items_parameters.shell_params.CompatibleParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.CompatibleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.CompatibleParams.compatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.CompatibleParams"
}

### gui.shared.items_parameters.shell_params.CriticalHitChanceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DECREASED", 
    "INCREASED", 
    "STANDARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.shared.items_parameters.shell_params.DAMAGE_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.shell_params.EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.items_parameters.shell_params.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.shared.items_parameters.shell_params.MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.items_parameters.shell_params.NORMALIZATION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.shell_params.NO_DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.shell_params.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.shared.items_parameters.shell_params.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.items_parameters.shell_params.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.PENETRATION_LOSS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.shell_params.PIERCING_POWER_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.shell_params.ParamsDictProxy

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

### gui.shared.items_parameters.shell_params.ParamsDictProxy._ParamsDictProxy__checkConditions

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy", 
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

### gui.shared.items_parameters.shell_params.ParamsDictProxy._ParamsDictProxy__loadAllValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy", 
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

### gui.shared.items_parameters.shell_params.ParamsDictProxy.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy", 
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

### gui.shared.items_parameters.shell_params.ParamsDictProxy.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy", 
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

### gui.shared.items_parameters.shell_params.ParamsDictProxy.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy", 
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

### gui.shared.items_parameters.shell_params.ParamsDictProxy.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy", 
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

### gui.shared.items_parameters.shell_params.ParamsDictProxy.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy", 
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

### gui.shared.items_parameters.shell_params.ParamsDictProxy.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy", 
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

### gui.shared.items_parameters.shell_params.RICOCHET_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.shell_params.SHELL_MECHANICS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

### gui.shared.items_parameters.shell_params.SHELL_TYPES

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

### gui.shared.items_parameters.shell_params.ShellParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ShellParams__getShellDescriptor", 
    "_ShellParams__getShellType", 
    "_ShellParams__isModernHE", 
    "_extractRawParams", 
    "_getCompatible", 
    "avgDamage", 
    "avgDamagePerSecond", 
    "avgMutableDamage", 
    "avgPiercingPower", 
    "caliber", 
    "compatibles", 
    "criticalHitChance", 
    "damage", 
    "explosionRadius", 
    "getParamsDict", 
    "isBasic", 
    "maxShotDistance", 
    "normalizationAngle", 
    "penetrationLoss", 
    "piercingPower", 
    "piercingPowerTable", 
    "ricochetAngle", 
    "screensArmorMultiplier", 
    "shotSpeed", 
    "stunDurationList", 
    "stunMaxDuration", 
    "stunMinDuration"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

### gui.shared.items_parameters.shell_params.ShellParams._ShellParams__getShellDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.ShellParams._ShellParams__getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.ShellParams._ShellParams__isModernHE

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.ShellParams._extractRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.ShellParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.ShellParams.avgDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.avgDamagePerSecond

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.avgMutableDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.avgPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.caliber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.compatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.criticalHitChance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.damage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.explosionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.getParamsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.ShellParams.isBasic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.maxShotDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.normalizationAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.penetrationLoss

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.piercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.piercingPowerTable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.ricochetAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.screensArmorMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.shotSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.stunDurationList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.stunMaxDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.ShellParams.stunMinDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

### gui.shared.items_parameters.shell_params.VehicleMechanicKeys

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

### gui.shared.items_parameters.shell_params._average

- Kind: function
- Signature: (listOfNumbers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "listOfNumbers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params._isDifferentValues

- Kind: function
- Signature: (paramName, parameters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "paramName", 
      "parameters"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.calcShellParams

- Kind: function
- Signature: (descriptors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descriptors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.computePiercingPowerAtDist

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

### gui.shared.items_parameters.shell_params.getBasicShell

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
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.getBustleFeedDamage

- Kind: function
- Signature: (vehDescr, shellDescr, baseDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehDescr", 
      "shellDescr", 
      "baseDamage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.getMechanicParameters

- Kind: function
- Signature: (mechanic, parameters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanic", 
      "parameters"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.getShellCalibrationDamage

- Kind: function
- Signature: (vehDescr, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehDescr", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.getShellCalibrationPiercingPower

- Kind: function
- Signature: (vehDescr, shellDescr, basePiercingPower)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehDescr", 
      "shellDescr", 
      "basePiercingPower"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.getShellDescriptors

- Kind: function
- Signature: (shellDescriptor, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellDescriptor", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.getShellImpactParams

- Kind: function
- Signature: (shellType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "shellType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.isBustleFeedShotGun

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
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.isShellCalibration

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
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.shell_params.isStunParamVisible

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

### gui.shared.items_parameters.shell_params.iteritems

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

### gui.shared.items_parameters.shell_params.old_div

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

### gui.shared.items_parameters.shell_params.round_py2_style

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

### gui.shared.items_parameters.shell_params.round_py2_style_int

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

- gui.shared.items_parameters.shell_params.CompatibleParams — DECLARES_METHOD → gui.shared.items_parameters.shell_params.CompatibleParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.CompatibleParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.CompatibleParams.compatibles (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.CompatibleParams — INHERITS → gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.CriticalHitChanceType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.clear (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.copy (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.items (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.keys (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.pop (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.update (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — DECLARES_METHOD → gui.shared.items_parameters.shell_params.OrderedDict.values (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ParamsDictProxy._ParamsDictProxy__checkConditions (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ParamsDictProxy._ParamsDictProxy__loadAllValues (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ParamsDictProxy.get (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ParamsDictProxy.items (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ParamsDictProxy.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ParamsDictProxy.keys (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ParamsDictProxy.pop (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ParamsDictProxy.values (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ShellParams._ShellParams__getShellDescriptor (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ShellParams._ShellParams__getShellType (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ShellParams._ShellParams__isModernHE (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ShellParams._extractRawParams (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ShellParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_METHOD → gui.shared.items_parameters.shell_params.ShellParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.avgDamage (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.avgDamagePerSecond (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.avgMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.caliber (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.compatibles (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.criticalHitChance (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.damage (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.explosionRadius (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.isBasic (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.maxShotDistance (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.normalizationAngle (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.penetrationLoss (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.piercingPower (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.piercingPowerTable (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.ricochetAngle (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.screensArmorMultiplier (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.shotSpeed (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.stunDurationList (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.stunMaxDuration (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — DECLARES_PROPERTY → gui.shared.items_parameters.shell_params.ShellParams.stunMinDuration (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams — INHERITS → gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.shell_params — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters.shell_params — IMPORTS → math (Runtime module namespace reference)
- gui.shared.items_parameters.shell_params — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:23Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 64 relationships.
