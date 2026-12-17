# battle_modifiers_ext.battle_modifier.modifier_appliers runtime API

- Module: battle_modifiers_ext.battle_modifier.modifier_appliers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:35Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.battle_modifier.modifier_appliers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "Any", 
    "BattleParams", 
    "DataType", 
    "Dict", 
    "List", 
    "ModifiersWithRemapping", 
    "Optional", 
    "Stun", 
    "TYPE_CHECKING", 
    "Union", 
    "UseType", 
    "VEHICLE_HEALTH_DECIMALS", 
    "WWTripleSoundConfig", 
    "_customAppliers", 
    "_dataTypeAppliers", 
    "_defaultAdd", 
    "_defaultMul", 
    "_defaultVal", 
    "_engineSoundsApplier", 
    "_exhaustEffectsApplier", 
    "_gunEffectsApplier", 
    "_gunPrefabEffectsApplier", 
    "_gunPrefabsApplier", 
    "_rootPrefabsMechanicEffectsApplier", 
    "_shellStunApplier", 
    "_shotEffectsApplier", 
    "_shotPrefabEffectsApplier", 
    "_soundNotificationsApplier", 
    "_vehicleEffectsApplier", 
    "absolute_import", 
    "ceilTo", 
    "chain", 
    "copy", 
    "g_cache", 
    "makeUseTypeMethods", 
    "registerParamAppliers", 
    "remappings_cache", 
    "round_py2_style_int", 
    "viewitems"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.BattleParams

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.DataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "DICT", 
    "FLOAT", 
    "HASHABLE_DICT", 
    "HASHABLE_TYPES", 
    "ID_TO_NAME", 
    "INT", 
    "NAMES", 
    "NAME_TO_ID", 
    "STRING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.Dict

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.List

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.ModifiersWithRemapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "EXHAUST_EFFECTS", 
    "GUN_EFFECTS", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SOUND_NOTIFICATIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.Stun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "damageDurationCoeff", 
    "damageEffectCoeff", 
    "guaranteedStunDuration", 
    "guaranteedStunEffect", 
    "stunDuration", 
    "stunFactor", 
    "stunRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.UseType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "ALL_WITH_UNDEFINED", 
    "DIMENSIONAL_TYPES", 
    "ID_TO_NAME", 
    "MUL", 
    "NAMES", 
    "NAME_TO_ID", 
    "NON_DIMENSIONAL_TYPES", 
    "UNDEFINED", 
    "VAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.VEHICLE_HEALTH_DECIMALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_WWTripleSoundConfig__eventNames", 
    "_configure", 
    "getEvents", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig._configure

- Kind: method
- Signature: (self, wwsound, wwsoundPC, wwsoundNPC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "wwsound", 
      "wwsoundPC", 
      "wwsoundNPC"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/sound_components.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig.getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/sound_components.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/sound_components.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._defaultAdd

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "val", 
      "paramVal", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._defaultMul

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "val", 
      "paramVal", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._defaultVal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "paramVal", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._engineSoundsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "paramVal", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._exhaustEffectsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._gunEffectsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._gunPrefabEffectsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._gunPrefabsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._rootPrefabsMechanicEffectsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._shellStunApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._shotEffectsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._shotPrefabEffectsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._soundNotificationsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers._vehicleEffectsApplier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "paramVal", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.ceilTo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "num", 
      "decimals", 
      "epsilon"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0.0004"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.makeUseTypeMethods

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "method", 
      "copy"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.registerParamAppliers

- Kind: function
- Signature: (paramId, dataType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "paramId", 
      "dataType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_appliers.round_py2_style_int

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.viewitems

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

- battle_modifiers_ext.battle_modifier.modifier_appliers.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.DataType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.ModifiersWithRemapping — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.Stun — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.UseType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig._configure (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig.getEvents (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig.isEmpty (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers — IMPORTS → battle_modifiers_ext.remappings_cache (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifier.modifier_appliers — IMPORTS → copy (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:35Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 16 relationships.
