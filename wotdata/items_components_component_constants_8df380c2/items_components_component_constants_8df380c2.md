# items.components.component_constants runtime API

- Module: items.components.component_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:59Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### items.components.component_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "ALLOWED_ATTACHMENT_SLOTS", 
    "ALLOWED_EMBLEM_SLOTS", 
    "ALLOWED_MISC_SLOTS", 
    "ALLOWED_PROJECTION_DECALS_ANCHORS", 
    "ALLOWED_SLOTS_ANCHORS", 
    "AutoShoot", 
    "Autoreload", 
    "ControllableReload", 
    "DEFAULT_ARMOR_HOMOGENIZATION", 
    "DEFAULT_DAMAGE_RANDOMIZATION", 
    "DEFAULT_ENABLE_TRACE_RICOCHET", 
    "DEFAULT_FAKE_TURRETS", 
    "DEFAULT_GUN_AUTORELOAD", 
    "DEFAULT_GUN_AUTOSHOOT", 
    "DEFAULT_GUN_BURST", 
    "DEFAULT_GUN_CLIP", 
    "DEFAULT_GUN_DUALGUN", 
    "DEFAULT_GUN_DUAL_ACCURACY", 
    "DEFAULT_GUN_TWINGUN", 
    "DEFAULT_HULL_VARIANT_MATCH", 
    "DEFAULT_INVISIBILITY_FACTOR", 
    "DEFAULT_MODERN_HE_OBSTACLE_PENETRATION", 
    "DEFAULT_MODERN_HE_SHIELD_PENETRATION", 
    "DEFAULT_PIERCING_POWER_RANDOMIZATION", 
    "DEFAULT_PIERCING_SPALLS", 
    "DEFAULT_PREMIUM_VEHICLE_XP_FACTOR", 
    "DEFAULT_SPECIFIC_FRICTION", 
    "DEFAULT_TRACK_HIT_VECTOR", 
    "DYNAMIC_SHOT_MAX_COUNT", 
    "DualAccuracy", 
    "DualGun", 
    "DynamicShotEffect", 
    "EMPTY_DICT", 
    "EMPTY_LIST", 
    "EMPTY_STRING", 
    "EMPTY_TAGS", 
    "EMPTY_TUPLE", 
    "HP_TO_WATTS", 
    "INFLUENCE_ALL", 
    "INFLUENCE_ALLY", 
    "INFLUENCE_ENEMY", 
    "INVALID_EFFECT_INDEX", 
    "KG_TO_NEWTON", 
    "KMH_TO_MS", 
    "LEVEL", 
    "MAIN_TRACK_PAIR_IDX", 
    "MODERN_HE_DAMAGE_ABSORPTION_FACTOR", 
    "MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_DESTRUCTIBLES", 
    "MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS", 
    "MS_TO_KMH", 
    "MultiGunState", 
    "MuzzleBrakeType", 
    "ONE_FLOAT", 
    "ONE_INT", 
    "ObjectSlotType", 
    "ShootImpulse", 
    "SoftException", 
    "TANKMEN_GROUPS", 
    "TrackState", 
    "TwinGun", 
    "UNDEFINED_ITEM_TYPE_ID", 
    "Vector3", 
    "ZERO_FLOAT", 
    "ZERO_INT", 
    "ZERO_TUPLE2", 
    "ZERO_VECTOR3", 
    "_ReadOnlyDict", 
    "absolute_import", 
    "collections", 
    "enum", 
    "reflectedNamedTuple"
  ]
}

### items.components.component_constants.AutoShoot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AutoShoot(maxShotDispersion, groupSize, shotDispersionPerShot, aimingDelay)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aimingDelay", 
    "groupSize", 
    "maxShotDispersion", 
    "shotDispersionPerShot"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.AutoShoot._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.AutoShoot", 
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

### items.components.component_constants.AutoShoot._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AutoShoot object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.AutoShoot", 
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

### items.components.component_constants.AutoShoot._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AutoShoot object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.AutoShoot", 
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

### items.components.component_constants.AutoShoot.aimingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.AutoShoot"
}

### items.components.component_constants.AutoShoot.groupSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.AutoShoot"
}

### items.components.component_constants.AutoShoot.maxShotDispersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.AutoShoot"
}

### items.components.component_constants.AutoShoot.shotDispersionPerShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.AutoShoot"
}

### items.components.component_constants.Autoreload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Autoreload(reloadTime, boostStartTime, boostResidueTime, boostFraction)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "boostFraction", 
    "boostResidueTime", 
    "boostStartTime", 
    "reloadTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.Autoreload._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.Autoreload", 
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

### items.components.component_constants.Autoreload._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Autoreload object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.Autoreload", 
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

### items.components.component_constants.Autoreload._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Autoreload object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.Autoreload", 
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

### items.components.component_constants.Autoreload.boostFraction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Autoreload"
}

### items.components.component_constants.Autoreload.boostResidueTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Autoreload"
}

### items.components.component_constants.Autoreload.boostStartTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Autoreload"
}

### items.components.component_constants.Autoreload.reloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Autoreload"
}

### items.components.component_constants.ControllableReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ControllableReload(allowToReloadAfterShot,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "allowToReloadAfterShot"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.ControllableReload._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.ControllableReload", 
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

### items.components.component_constants.ControllableReload._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ControllableReload object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.ControllableReload", 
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

### items.components.component_constants.ControllableReload._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ControllableReload object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.ControllableReload", 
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

### items.components.component_constants.ControllableReload.allowToReloadAfterShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.ControllableReload"
}

### items.components.component_constants.DEFAULT_ARMOR_HOMOGENIZATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.DEFAULT_DAMAGE_RANDOMIZATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.DEFAULT_ENABLE_TRACE_RICOCHET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.component_constants.DEFAULT_GUN_AUTORELOAD

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "reloadTime", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "boostStartTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "boostResidueTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "boostFraction", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.Autoreload"
}

### items.components.component_constants.DEFAULT_GUN_AUTOSHOOT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "maxShotDispersion", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "groupSize", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "shotDispersionPerShot", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "aimingDelay", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.AutoShoot"
}

### items.components.component_constants.DEFAULT_GUN_DUALGUN

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "chargeTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "shootImpulse", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "reloadLockTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "reloadTimes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "rateTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "chargeThreshold", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "afterShotDelay", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "preChargeIndication", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "chargeCancelTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DEFAULT_GUN_DUAL_ACCURACY

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "afterShotDispersionAngle", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "coolingDelay", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.DualAccuracy"
}

### items.components.component_constants.DEFAULT_GUN_TWINGUN

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "afterShotDelay", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "gunMarkerOffset", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "shootImpulse", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "twinGunReloadTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.TwinGun"
}

### items.components.component_constants.DEFAULT_INVISIBILITY_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.DEFAULT_MODERN_HE_OBSTACLE_PENETRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.component_constants.DEFAULT_MODERN_HE_SHIELD_PENETRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.component_constants.DEFAULT_PIERCING_POWER_RANDOMIZATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.DEFAULT_PIERCING_SPALLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.component_constants.DEFAULT_PREMIUM_VEHICLE_XP_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.DEFAULT_SPECIFIC_FRICTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.DYNAMIC_SHOT_MAX_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.DualAccuracy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DualAccuracy(afterShotDispersionAngle, coolingDelay)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "afterShotDispersionAngle", 
    "coolingDelay"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.DualAccuracy._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DualAccuracy", 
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

### items.components.component_constants.DualAccuracy._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DualAccuracy object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DualAccuracy", 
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

### items.components.component_constants.DualAccuracy._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DualAccuracy object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DualAccuracy", 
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

### items.components.component_constants.DualAccuracy.afterShotDispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualAccuracy"
}

### items.components.component_constants.DualAccuracy.coolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualAccuracy"
}

### items.components.component_constants.DualGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DualGun(chargeTime, shootImpulse, reloadLockTime, reloadTimes, rateTime, chargeThreshold, afterShotDelay, preChargeIndication, chargeCancelTime)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "afterShotDelay", 
    "chargeCancelTime", 
    "chargeThreshold", 
    "chargeTime", 
    "preChargeIndication", 
    "rateTime", 
    "reloadLockTime", 
    "reloadTimes", 
    "shootImpulse"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.DualGun._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DualGun", 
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

### items.components.component_constants.DualGun._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DualGun object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DualGun", 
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

### items.components.component_constants.DualGun._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DualGun object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DualGun", 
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

### items.components.component_constants.DualGun.afterShotDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DualGun.chargeCancelTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DualGun.chargeThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DualGun.chargeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DualGun.preChargeIndication

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DualGun.rateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DualGun.reloadLockTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DualGun.reloadTimes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DualGun.shootImpulse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DualGun"
}

### items.components.component_constants.DynamicShotEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DynamicShotEffect(effectsIndex, minShotsCount, maxShotsCount)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "effectsIndex", 
    "maxShotsCount", 
    "minShotsCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.DynamicShotEffect._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DynamicShotEffect", 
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

### items.components.component_constants.DynamicShotEffect._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DynamicShotEffect object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DynamicShotEffect", 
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

### items.components.component_constants.DynamicShotEffect._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DynamicShotEffect object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.DynamicShotEffect", 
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

### items.components.component_constants.DynamicShotEffect.effectsIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

### items.components.component_constants.DynamicShotEffect.maxShotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

### items.components.component_constants.DynamicShotEffect.minShotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.DynamicShotEffect"
}

### items.components.component_constants.EMPTY_DICT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "items.components.component_constants._ReadOnlyDict"
}

### items.components.component_constants.EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.component_constants.HP_TO_WATTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.INFLUENCE_ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.INFLUENCE_ALLY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.INFLUENCE_ENEMY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.INVALID_EFFECT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.KG_TO_NEWTON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.KMH_TO_MS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.MAIN_TRACK_PAIR_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.MODERN_HE_DAMAGE_ABSORPTION_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_DESTRUCTIBLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.MS_TO_KMH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.MultiGunState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MultiGunState(gunIndexes, multiGun)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gunIndexes", 
    "multiGun"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.MultiGunState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.MultiGunState", 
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

### items.components.component_constants.MultiGunState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MultiGunState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.MultiGunState", 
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

### items.components.component_constants.MultiGunState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MultiGunState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.MultiGunState", 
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

### items.components.component_constants.MultiGunState.gunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.MultiGunState"
}

### items.components.component_constants.MultiGunState.multiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.MultiGunState"
}

### items.components.component_constants.MuzzleBrakeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ANGLED", 
    "HORIZONTAL", 
    "NONE", 
    "RADIAL", 
    "VERTICAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### items.components.component_constants.ONE_FLOAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.ONE_INT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.ObjectSlotType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "ATTACHMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.component_constants.ShootImpulse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ShootImpulse(magnitude, applicationPoint, isStillSafe)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applicationPoint", 
    "isStillSafe", 
    "magnitude"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.ShootImpulse._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.ShootImpulse", 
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

### items.components.component_constants.ShootImpulse._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ShootImpulse object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.ShootImpulse", 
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

### items.components.component_constants.ShootImpulse._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ShootImpulse object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.ShootImpulse", 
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

### items.components.component_constants.ShootImpulse.applicationPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.ShootImpulse"
}

### items.components.component_constants.ShootImpulse.isStillSafe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.ShootImpulse"
}

### items.components.component_constants.ShootImpulse.magnitude

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.ShootImpulse"
}

### items.components.component_constants.SoftException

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

### items.components.component_constants.TrackState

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

### items.components.component_constants.TrackState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.TrackState", 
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

### items.components.component_constants.TrackState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.TrackState", 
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

### items.components.component_constants.TrackState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.TrackState", 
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

### items.components.component_constants.TrackState.hitPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TrackState"
}

### items.components.component_constants.TrackState.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TrackState"
}

### items.components.component_constants.TrackState.isDebris

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TrackState"
}

### items.components.component_constants.TwinGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TwinGun(afterShotDelay, gunMarkerOffset, shootImpulse, twinGunReloadTime)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "afterShotDelay", 
    "gunMarkerOffset", 
    "shootImpulse", 
    "twinGunReloadTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.component_constants.TwinGun._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants.TwinGun", 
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

### items.components.component_constants.TwinGun._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TwinGun object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.component_constants.TwinGun", 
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

### items.components.component_constants.TwinGun._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TwinGun object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.component_constants.TwinGun", 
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

### items.components.component_constants.TwinGun.afterShotDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TwinGun"
}

### items.components.component_constants.TwinGun.gunMarkerOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TwinGun"
}

### items.components.component_constants.TwinGun.shootImpulse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TwinGun"
}

### items.components.component_constants.TwinGun.twinGunReloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.TwinGun"
}

### items.components.component_constants.UNDEFINED_ITEM_TYPE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### items.components.component_constants.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

### items.components.component_constants.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

### items.components.component_constants.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

### items.components.component_constants.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

### items.components.component_constants.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "items.components.component_constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### items.components.component_constants.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.component_constants.Vector3"
}

### items.components.component_constants.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.component_constants.Vector3"
}

### items.components.component_constants.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.component_constants.Vector3"
}

### items.components.component_constants.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.component_constants.Vector3"
}

### items.components.component_constants.ZERO_FLOAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.component_constants.ZERO_INT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.component_constants._ReadOnlyDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.components.component_constants._ReadOnlyDict.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.component_constants._ReadOnlyDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "E"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/component_constants.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.components.component_constants.reflectedNamedTuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.component_constants.AutoShoot — DECLARES_METHOD → items.components.component_constants.AutoShoot._asdict (Runtime class dictionary)
- items.components.component_constants.AutoShoot — DECLARES_METHOD → items.components.component_constants.AutoShoot._make (Runtime class dictionary)
- items.components.component_constants.AutoShoot — DECLARES_METHOD → items.components.component_constants.AutoShoot._replace (Runtime class dictionary)
- items.components.component_constants.AutoShoot — DECLARES_PROPERTY → items.components.component_constants.AutoShoot.aimingDelay (Runtime property descriptor)
- items.components.component_constants.AutoShoot — DECLARES_PROPERTY → items.components.component_constants.AutoShoot.groupSize (Runtime property descriptor)
- items.components.component_constants.AutoShoot — DECLARES_PROPERTY → items.components.component_constants.AutoShoot.maxShotDispersion (Runtime property descriptor)
- items.components.component_constants.AutoShoot — DECLARES_PROPERTY → items.components.component_constants.AutoShoot.shotDispersionPerShot (Runtime property descriptor)
- items.components.component_constants.AutoShoot — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.Autoreload — DECLARES_METHOD → items.components.component_constants.Autoreload._asdict (Runtime class dictionary)
- items.components.component_constants.Autoreload — DECLARES_METHOD → items.components.component_constants.Autoreload._make (Runtime class dictionary)
- items.components.component_constants.Autoreload — DECLARES_METHOD → items.components.component_constants.Autoreload._replace (Runtime class dictionary)
- items.components.component_constants.Autoreload — DECLARES_PROPERTY → items.components.component_constants.Autoreload.boostFraction (Runtime property descriptor)
- items.components.component_constants.Autoreload — DECLARES_PROPERTY → items.components.component_constants.Autoreload.boostResidueTime (Runtime property descriptor)
- items.components.component_constants.Autoreload — DECLARES_PROPERTY → items.components.component_constants.Autoreload.boostStartTime (Runtime property descriptor)
- items.components.component_constants.Autoreload — DECLARES_PROPERTY → items.components.component_constants.Autoreload.reloadTime (Runtime property descriptor)
- items.components.component_constants.Autoreload — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.ControllableReload — DECLARES_METHOD → items.components.component_constants.ControllableReload._asdict (Runtime class dictionary)
- items.components.component_constants.ControllableReload — DECLARES_METHOD → items.components.component_constants.ControllableReload._make (Runtime class dictionary)
- items.components.component_constants.ControllableReload — DECLARES_METHOD → items.components.component_constants.ControllableReload._replace (Runtime class dictionary)
- items.components.component_constants.ControllableReload — DECLARES_PROPERTY → items.components.component_constants.ControllableReload.allowToReloadAfterShot (Runtime property descriptor)
- items.components.component_constants.ControllableReload — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.DualAccuracy — DECLARES_METHOD → items.components.component_constants.DualAccuracy._asdict (Runtime class dictionary)
- items.components.component_constants.DualAccuracy — DECLARES_METHOD → items.components.component_constants.DualAccuracy._make (Runtime class dictionary)
- items.components.component_constants.DualAccuracy — DECLARES_METHOD → items.components.component_constants.DualAccuracy._replace (Runtime class dictionary)
- items.components.component_constants.DualAccuracy — DECLARES_PROPERTY → items.components.component_constants.DualAccuracy.afterShotDispersionAngle (Runtime property descriptor)
- items.components.component_constants.DualAccuracy — DECLARES_PROPERTY → items.components.component_constants.DualAccuracy.coolingDelay (Runtime property descriptor)
- items.components.component_constants.DualAccuracy — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.DualGun — DECLARES_METHOD → items.components.component_constants.DualGun._asdict (Runtime class dictionary)
- items.components.component_constants.DualGun — DECLARES_METHOD → items.components.component_constants.DualGun._make (Runtime class dictionary)
- items.components.component_constants.DualGun — DECLARES_METHOD → items.components.component_constants.DualGun._replace (Runtime class dictionary)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.afterShotDelay (Runtime property descriptor)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.chargeCancelTime (Runtime property descriptor)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.chargeThreshold (Runtime property descriptor)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.chargeTime (Runtime property descriptor)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.preChargeIndication (Runtime property descriptor)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.rateTime (Runtime property descriptor)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.reloadLockTime (Runtime property descriptor)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.reloadTimes (Runtime property descriptor)
- items.components.component_constants.DualGun — DECLARES_PROPERTY → items.components.component_constants.DualGun.shootImpulse (Runtime property descriptor)
- items.components.component_constants.DualGun — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.DynamicShotEffect — DECLARES_METHOD → items.components.component_constants.DynamicShotEffect._asdict (Runtime class dictionary)
- items.components.component_constants.DynamicShotEffect — DECLARES_METHOD → items.components.component_constants.DynamicShotEffect._make (Runtime class dictionary)
- items.components.component_constants.DynamicShotEffect — DECLARES_METHOD → items.components.component_constants.DynamicShotEffect._replace (Runtime class dictionary)
- items.components.component_constants.DynamicShotEffect — DECLARES_PROPERTY → items.components.component_constants.DynamicShotEffect.effectsIndex (Runtime property descriptor)
- items.components.component_constants.DynamicShotEffect — DECLARES_PROPERTY → items.components.component_constants.DynamicShotEffect.maxShotsCount (Runtime property descriptor)
- items.components.component_constants.DynamicShotEffect — DECLARES_PROPERTY → items.components.component_constants.DynamicShotEffect.minShotsCount (Runtime property descriptor)
- items.components.component_constants.DynamicShotEffect — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.MultiGunState — DECLARES_METHOD → items.components.component_constants.MultiGunState._asdict (Runtime class dictionary)
- items.components.component_constants.MultiGunState — DECLARES_METHOD → items.components.component_constants.MultiGunState._make (Runtime class dictionary)
- items.components.component_constants.MultiGunState — DECLARES_METHOD → items.components.component_constants.MultiGunState._replace (Runtime class dictionary)
- items.components.component_constants.MultiGunState — DECLARES_PROPERTY → items.components.component_constants.MultiGunState.gunIndexes (Runtime property descriptor)
- items.components.component_constants.MultiGunState — DECLARES_PROPERTY → items.components.component_constants.MultiGunState.multiGun (Runtime property descriptor)
- items.components.component_constants.MultiGunState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.MuzzleBrakeType — INHERITS → enum.IntEnum (Runtime class __bases__)
- items.components.component_constants.ObjectSlotType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.component_constants.ShootImpulse — DECLARES_METHOD → items.components.component_constants.ShootImpulse._asdict (Runtime class dictionary)
- items.components.component_constants.ShootImpulse — DECLARES_METHOD → items.components.component_constants.ShootImpulse._make (Runtime class dictionary)
- items.components.component_constants.ShootImpulse — DECLARES_METHOD → items.components.component_constants.ShootImpulse._replace (Runtime class dictionary)
- items.components.component_constants.ShootImpulse — DECLARES_PROPERTY → items.components.component_constants.ShootImpulse.applicationPoint (Runtime property descriptor)
- items.components.component_constants.ShootImpulse — DECLARES_PROPERTY → items.components.component_constants.ShootImpulse.isStillSafe (Runtime property descriptor)
- items.components.component_constants.ShootImpulse — DECLARES_PROPERTY → items.components.component_constants.ShootImpulse.magnitude (Runtime property descriptor)
- items.components.component_constants.ShootImpulse — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.component_constants.TrackState — DECLARES_METHOD → items.components.component_constants.TrackState._asdict (Runtime class dictionary)
- items.components.component_constants.TrackState — DECLARES_METHOD → items.components.component_constants.TrackState._make (Runtime class dictionary)
- items.components.component_constants.TrackState — DECLARES_METHOD → items.components.component_constants.TrackState._replace (Runtime class dictionary)
- items.components.component_constants.TrackState — DECLARES_PROPERTY → items.components.component_constants.TrackState.hitPoint (Runtime property descriptor)
- items.components.component_constants.TrackState — DECLARES_PROPERTY → items.components.component_constants.TrackState.isBroken (Runtime property descriptor)
- items.components.component_constants.TrackState — DECLARES_PROPERTY → items.components.component_constants.TrackState.isDebris (Runtime property descriptor)
- items.components.component_constants.TrackState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.TwinGun — DECLARES_METHOD → items.components.component_constants.TwinGun._asdict (Runtime class dictionary)
- items.components.component_constants.TwinGun — DECLARES_METHOD → items.components.component_constants.TwinGun._make (Runtime class dictionary)
- items.components.component_constants.TwinGun — DECLARES_METHOD → items.components.component_constants.TwinGun._replace (Runtime class dictionary)
- items.components.component_constants.TwinGun — DECLARES_PROPERTY → items.components.component_constants.TwinGun.afterShotDelay (Runtime property descriptor)
- items.components.component_constants.TwinGun — DECLARES_PROPERTY → items.components.component_constants.TwinGun.gunMarkerOffset (Runtime property descriptor)
- items.components.component_constants.TwinGun — DECLARES_PROPERTY → items.components.component_constants.TwinGun.shootImpulse (Runtime property descriptor)
- items.components.component_constants.TwinGun — DECLARES_PROPERTY → items.components.component_constants.TwinGun.twinGunReloadTime (Runtime property descriptor)
- items.components.component_constants.TwinGun — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.angle (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.cross2D (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.distSqrTo (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.distTo (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.dot (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.flatDistSqrTo (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.flatDistTo (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.getVector (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.isFinite (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.isZero (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.list (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.normalise (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.scale (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.set (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.setPitchYaw (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.setVector (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.signedAngle (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_METHOD → items.components.component_constants.Vector3.tuple (Runtime class dictionary)
- items.components.component_constants.Vector3 — DECLARES_PROPERTY → items.components.component_constants.Vector3.isReference (Runtime property descriptor)
- items.components.component_constants.Vector3 — DECLARES_PROPERTY → items.components.component_constants.Vector3.length (Runtime property descriptor)
- items.components.component_constants.Vector3 — DECLARES_PROPERTY → items.components.component_constants.Vector3.lengthSquared (Runtime property descriptor)
- items.components.component_constants.Vector3 — DECLARES_PROPERTY → items.components.component_constants.Vector3.pitch (Runtime property descriptor)
- items.components.component_constants.Vector3 — DECLARES_PROPERTY → items.components.component_constants.Vector3.x (Runtime property descriptor)
- items.components.component_constants.Vector3 — DECLARES_PROPERTY → items.components.component_constants.Vector3.y (Runtime property descriptor)
- items.components.component_constants.Vector3 — DECLARES_PROPERTY → items.components.component_constants.Vector3.yaw (Runtime property descriptor)
- items.components.component_constants.Vector3 — DECLARES_PROPERTY → items.components.component_constants.Vector3.z (Runtime property descriptor)
- items.components.component_constants.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.components.component_constants._ReadOnlyDict — DECLARES_METHOD → items.components.component_constants._ReadOnlyDict.update (Runtime class dictionary)
- items.components.component_constants._ReadOnlyDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.components.component_constants — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.AutoShoot (Instance found in module global namespace)
- items.components.component_constants — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.Autoreload (Instance found in module global namespace)
- items.components.component_constants — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.DualAccuracy (Instance found in module global namespace)
- items.components.component_constants — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.DualGun (Instance found in module global namespace)
- items.components.component_constants — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.TwinGun (Instance found in module global namespace)
- items.components.component_constants — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants._ReadOnlyDict (Instance found in module global namespace)
- items.components.component_constants — IMPORTS → collections (Runtime module namespace reference)
- items.components.component_constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:59Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 115 relationships.
