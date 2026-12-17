# battle_modifiers_ext.modification_cache.vehicle_modifications runtime API

- Module: battle_modifiers_ext.modification_cache.vehicle_modifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:41Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.modification_cache.vehicle_modifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "BattleParams", 
    "DEBUG_MODIFIERS", 
    "DEFAULT_GUN_AUTORELOAD", 
    "DEFAULT_GUN_AUTOSHOOT", 
    "DEFAULT_GUN_BURST", 
    "DEFAULT_GUN_CLIP", 
    "DEFAULT_GUN_DUALGUN", 
    "DEFAULT_GUN_DUAL_ACCURACY", 
    "DEFAULT_GUN_TWINGUN", 
    "Dict", 
    "DynamicShotEffect", 
    "INVALID_EFFECT_INDEX", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "KMH_TO_MS", 
    "LOG_DEBUG", 
    "List", 
    "MAX_VEHICLE_CACHE_LAYER_COUNT", 
    "MS_TO_KMH", 
    "ModificationCache", 
    "ModifierDomain", 
    "ModifiersContext", 
    "Optional", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "TYPE_CHECKING", 
    "TrackPair", 
    "Tuple", 
    "Type", 
    "USE_VEHICLE_CACHE", 
    "VEHICLE_MODE", 
    "Vector2", 
    "VehicleModificationCache", 
    "VehicleModifier", 
    "ZERO_FLOAT", 
    "absolute_import", 
    "acos", 
    "atan", 
    "copy", 
    "cos", 
    "createShellType", 
    "division", 
    "g_cache", 
    "init", 
    "tan", 
    "viewitems", 
    "viewvalues"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.BattleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 110, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.DEBUG_MODIFIERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.DEFAULT_GUN_AUTORELOAD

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.DEFAULT_GUN_AUTOSHOOT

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.DEFAULT_GUN_DUALGUN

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.DEFAULT_GUN_DUAL_ACCURACY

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.DEFAULT_GUN_TWINGUN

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect", 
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

### battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DynamicShotEffect object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect", 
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

### battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DynamicShotEffect object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect", 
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

### battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect.effectsIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect.maxShotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect.minShotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.INVALID_EFFECT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.KMH_TO_MS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.LOG_DEBUG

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.MAX_VEHICLE_CACHE_LAYER_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.MS_TO_KMH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_LAYER_COUNT", 
    "_addLayer", 
    "_layerIdQueue", 
    "_maxLayerCount", 
    "_modifications", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache._addLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layerId", 
      "initValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/modification_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/modification_cache.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.ModifierDomain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "COMMON", 
    "CONSTANTS", 
    "DEFAULT", 
    "ENGINE", 
    "FAKE", 
    "GUN", 
    "GUN_COMPONENTS", 
    "HULL", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "PHYSICS", 
    "RADIO", 
    "SHELL", 
    "SHELL_COMPONENTS", 
    "SHELL_TYPE", 
    "SHOT", 
    "SHOT_COMPONENTS", 
    "TURRET", 
    "TURRET_COMPONENTS", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEH_TYPE", 
    "VEH_TYPE_COMPONENTS", 
    "VSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ModifiersContext__modificationCtx", 
    "_ModifiersContext__modifiers", 
    "modificationCtx", 
    "modifiers"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext.modificationCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.SHELL_MECHANICS_TYPE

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.SHELL_TYPES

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackPair(hitTesterManager, materials, healthParams, breakMode)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "breakMode", 
    "healthParams", 
    "hitTester", 
    "hitTesterManager", 
    "materials"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair", 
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

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackPair object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair", 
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

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackPair object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair", 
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

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.breakMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.healthParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.hitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.hitTesterManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.materials

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.USE_VEHICLE_CACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VEHICLE_MODE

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT_LAYER_COUNT", 
    "_VehicleModificationCache__addModification", 
    "_VehicleModificationCache__getVehId", 
    "get"
  ], 
  "bases": [
    "battle_modifiers_ext.modification_cache.modification_cache.ModificationCache"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache._VehicleModificationCache__addModification

- Kind: method
- Signature: (self, vehType, battleModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "battleModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache._VehicleModificationCache__getVehId

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache.get

- Kind: method
- Signature: (self, vehType, battleModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "battleModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_VehicleModifier__modifyChassis", 
    "_VehicleModifier__modifyEngine", 
    "_VehicleModifier__modifyFuelTanks", 
    "_VehicleModifier__modifyGun", 
    "_VehicleModifier__modifyHull", 
    "_VehicleModifier__modifyHullCustomEffects", 
    "_VehicleModifier__modifyPhysics", 
    "_VehicleModifier__modifyPhysicsClient", 
    "_VehicleModifier__modifyPhysicsServer", 
    "_VehicleModifier__modifyRadio", 
    "_VehicleModifier__modifyShell", 
    "_VehicleModifier__modifyShellType", 
    "_VehicleModifier__modifyShot", 
    "_VehicleModifier__modifyTurret", 
    "_VehicleModifier__modifyVehicleEffects", 
    "_modifyVehType", 
    "modifyVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyChassis

- Kind: method
- Signature: (cls, chassis, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "chassis", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyEngine

- Kind: method
- Signature: (cls, engine, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "engine", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyFuelTanks

- Kind: method
- Signature: (cls, fuelTank, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "fuelTank", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyGun

- Kind: method
- Signature: (cls, gun, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "gun", 
      "modifiers"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyHull

- Kind: method
- Signature: (cls, hull, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "hull", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyHullCustomEffects

- Kind: method
- Signature: (cls, customEffects, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "customEffects", 
      "modifiers"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyPhysics

- Kind: method
- Signature: (cls, physics, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "physics", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyPhysicsClient

- Kind: method
- Signature: (cls, physics, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "physics", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyPhysicsServer

- Kind: method
- Signature: (cls, physics, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "physics", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyRadio

- Kind: method
- Signature: (cls, radio, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "radio", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyShell

- Kind: method
- Signature: (cls, gun, shell, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "gun", 
      "shell", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyShellType

- Kind: method
- Signature: (cls, gun, shell, shellType, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "gun", 
      "shell", 
      "shellType", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyShot

- Kind: method
- Signature: (cls, gun, shot, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "gun", 
      "shot", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyTurret

- Kind: method
- Signature: (cls, turret, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "turret", 
      "modifiers"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyVehicleEffects

- Kind: method
- Signature: (cls, vehEffects, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehEffects", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._modifyVehType

- Kind: method
- Signature: (cls, vehType, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehType", 
      "modifiers"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier.modifyVehicle

- Kind: method
- Signature: (cls, vehType, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehType", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.ZERO_FLOAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.acos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

acos(x)

Return the arc cosine (measured in radians) of x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "acos(x)\n\nReturn the arc cosine (measured in radians) of x.", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.atan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atan(x)

Return the arc tangent (measured in radians) of x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "atan(x)\n\nReturn the arc tangent (measured in radians) of x.", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.cos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cos(x)

Return the cosine of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cos(x)\n\nReturn the cosine of x (measured in radians).", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.createShellType

- Kind: function
- Signature: (typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shell_components.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.init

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
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/vehicle_modifications.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.tan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tan(x)

Return the tangent of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "tan(x)\n\nReturn the tangent of x (measured in radians).", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.modification_cache.vehicle_modifications.viewitems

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

### battle_modifiers_ext.modification_cache.vehicle_modifications.viewvalues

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
    "first_line": 296, 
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

- battle_modifiers_ext.modification_cache.vehicle_modifications.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect._asdict (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect._make (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect._replace (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect.effectsIndex (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect.maxShotsCount (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect.minShotsCount (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.DynamicShotEffect — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache._addLayer (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache.clear (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.ModificationCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.ModifierDomain — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext.modificationCtx (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext.modifiers (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.ModifiersContext — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair._asdict (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair._make (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair._replace (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.breakMode (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.healthParams (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.hitTester (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.hitTesterManager (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair.materials (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.TrackPair — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Type — INHERITS → typing.Generic (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.angle (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.cross2D (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.distSqrTo (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.distTo (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.dot (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.flatDistSqrTo (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.flatDistTo (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.getVector (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.isFinite (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.list (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.normalise (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.scale (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.set (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.setPitchYaw (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.setVector (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.signedAngle (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.tuple (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.isReference (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.length (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.lengthSquared (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.x (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — DECLARES_PROPERTY → battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2.y (Runtime property descriptor)
- battle_modifiers_ext.modification_cache.vehicle_modifications.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache._VehicleModificationCache__addModification (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache._VehicleModificationCache__getVehId (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache.get (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModificationCache — INHERITS → battle_modifiers_ext.modification_cache.modification_cache.ModificationCache (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyChassis (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyEngine (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyFuelTanks (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyGun (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyHull (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyHullCustomEffects (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyPhysics (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyPhysicsClient (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyPhysicsServer (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyRadio (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyShell (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyShellType (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyShot (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyTurret (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._VehicleModifier__modifyVehicleEffects (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier._modifyVehType (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — DECLARES_METHOD → battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier.modifyVehicle (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.vehicle_modifications.VehicleModifier — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.vehicle_modifications — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.AutoShoot (Instance found in module global namespace)
- battle_modifiers_ext.modification_cache.vehicle_modifications — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.Autoreload (Instance found in module global namespace)
- battle_modifiers_ext.modification_cache.vehicle_modifications — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.DualAccuracy (Instance found in module global namespace)
- battle_modifiers_ext.modification_cache.vehicle_modifications — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.DualGun (Instance found in module global namespace)
- battle_modifiers_ext.modification_cache.vehicle_modifications — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.TwinGun (Instance found in module global namespace)
- battle_modifiers_ext.modification_cache.vehicle_modifications — IMPORTS → copy (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:41Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 82 relationships.
