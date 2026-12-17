# battle_modifiers_ext.modification_cache.constants_modifications runtime API

- Module: battle_modifiers_ext.modification_cache.constants_modifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:40Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.modification_cache.constants_modifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AOI", 
    "BattleParams", 
    "CONSTANTS_ORIGINAL", 
    "ConstantsModification", 
    "ConstantsModificationCache", 
    "ConstantsSet", 
    "MAX_CONSTANTS_CACHE_LAYER_COUNT", 
    "ModificationCache", 
    "ModifierDomain", 
    "Optional", 
    "TYPE_CHECKING", 
    "USE_CONSTANTS_CACHE", 
    "Union", 
    "absolute_import", 
    "g_cache", 
    "init"
  ]
}

### battle_modifiers_ext.modification_cache.constants_modifications.AOI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CIRCULAR_AOI_MARGIN", 
    "ENABLE_MANUAL_RULES", 
    "UPDATE_INTERVAL", 
    "VEHICLE_CIRCULAR_AOI_RADIUS", 
    "VEHICLE_CIRCULAR_AOI_RADIUS_HYSTERESIS_MARGIN"
  ], 
  "bases": []
}

### battle_modifiers_ext.modification_cache.constants_modifications.BattleParams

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

### battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_ConstantsModification__modifyConstants"
  ], 
  "bases": [
    "battle_modifiers_common.battle_modifiers.ConstantsSet"
  ]
}

### battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModification._ConstantsModification__modifyConstants

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/constants_modifications.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModificationCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DEFAULT_LAYER_COUNT", 
    "get"
  ], 
  "bases": [
    "battle_modifiers_ext.modification_cache.modification_cache.ModificationCache"
  ]
}

### battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModificationCache.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModificationCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleModifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/constants_modifications.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.constants_modifications.ConstantsSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "VEHICLE_CIRCULAR_AOI_RADIUS", 
    "VEHICLE_CIRCULAR_AOI_RADIUS_HYSTERESIS_MARGIN"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### battle_modifiers_ext.modification_cache.constants_modifications.MAX_CONSTANTS_CACHE_LAYER_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache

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

### battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache._addLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache", 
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

### battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache", 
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

### battle_modifiers_ext.modification_cache.constants_modifications.ModifierDomain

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

### battle_modifiers_ext.modification_cache.constants_modifications.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.modification_cache.constants_modifications.USE_CONSTANTS_CACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.modification_cache.constants_modifications.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/constants_modifications.py", 
    "first_line": 83, 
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

- battle_modifiers_ext.modification_cache.constants_modifications.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModificationCache.get (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModificationCache — INHERITS → battle_modifiers_ext.modification_cache.modification_cache.ModificationCache (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModification — DECLARES_METHOD → battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModification._ConstantsModification__modifyConstants (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.constants_modifications.ConstantsModification — INHERITS → battle_modifiers_common.battle_modifiers.ConstantsSet (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.constants_modifications.ConstantsSet — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache._addLayer (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache.clear (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.constants_modifications.ModificationCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.constants_modifications.ModifierDomain — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:40Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 10 relationships.
