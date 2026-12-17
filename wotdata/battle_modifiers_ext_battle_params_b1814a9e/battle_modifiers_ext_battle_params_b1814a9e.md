# battle_modifiers_ext.battle_params runtime API

- Module: battle_modifiers_ext.battle_params
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:39Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.battle_params

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "Any", 
    "BATTLE_PARAMS_XML_PATH", 
    "BaseBattleParam", 
    "BaseClientParamData", 
    "BattleParam", 
    "BattleParamStub", 
    "BattleParams", 
    "BattleParamsCache", 
    "ClientDomain", 
    "ClientParamData", 
    "DataType", 
    "DefaultClientParamData", 
    "FakeBattleParam", 
    "FakeClientParamData", 
    "IS_CLIENT", 
    "ModifierDomain", 
    "ModifierScope", 
    "Optional", 
    "PhysicalType", 
    "ResMgr", 
    "Serializable", 
    "Set", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "UseType", 
    "_ERR_TEMPLATE", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "listvalues", 
    "readRestrictions", 
    "registerParamAppliers", 
    "registerParamReaders", 
    "viewitems"
  ]
}

### battle_modifiers_ext.battle_params.BATTLE_PARAMS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.battle_params.BaseBattleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clientData", 
    "domain", 
    "id", 
    "isHashable", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

### battle_modifiers_ext.battle_params.BaseBattleParam.isHashable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BaseBattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BaseClientParamData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "physicalType", 
    "resName", 
    "useTypes"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

### battle_modifiers_ext.battle_params.BattleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initFromConfig", 
    "dataType", 
    "isHashable", 
    "maxValue", 
    "minValue", 
    "readClientData", 
    "readDataType", 
    "readDomain", 
    "readId", 
    "readScope", 
    "validators"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

### battle_modifiers_ext.battle_params.BattleParam._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParam.isHashable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParam.readClientData

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParam.readDataType

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParam.readDomain

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParam.readId

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParam.readScope

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParamStub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initFromConfig"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

### battle_modifiers_ext.battle_params.BattleParamStub._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParamStub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParams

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

### battle_modifiers_ext.battle_params.BattleParamsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattleParamsCache__initFromConfig", 
    "_BattleParamsCache__params", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_params.BattleParamsCache._BattleParamsCache__initFromConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParamsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.BattleParamsCache.get

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParamsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ClientDomain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ACCURACY", 
    "ALL", 
    "ARMOR_PIERCING", 
    "BATTLE_PARAMS", 
    "CONCEALMENT", 
    "DAMAGE_DEALING", 
    "MOBILITY", 
    "RANDOMIZATION", 
    "SUSTAINING", 
    "UNDEFINED", 
    "VISIBILITY", 
    "VITALITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_params.ClientParamData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ClientParamData__readDomain", 
    "_ClientParamData__readPhysicalType", 
    "_initFromConfig", 
    "_readResName", 
    "_readUseTypes"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseClientParamData"
  ]
}

### battle_modifiers_ext.battle_params.ClientParamData._ClientParamData__readDomain

- Kind: method
- Signature: (tName, useTypes, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tName", 
      "useTypes", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ClientParamData._ClientParamData__readPhysicalType

- Kind: method
- Signature: (tName, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tName", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ClientParamData._initFromConfig

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientConfig", 
      "techName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ClientParamData._readResName

- Kind: method
- Signature: (cls, techName, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "techName", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ClientParamData._readUseTypes

- Kind: method
- Signature: (tName, physicalType, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tName", 
      "physicalType", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.DataType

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

### battle_modifiers_ext.battle_params.DefaultClientParamData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_initFromConfig", 
    "_initFromDescr"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseClientParamData"
  ]
}

### battle_modifiers_ext.battle_params.DefaultClientParamData._initFromConfig

- Kind: method
- Signature: (self, source, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.DefaultClientParamData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.DefaultClientParamData._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.DefaultClientParamData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeBattleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FakeBattleParam__descr", 
    "_FakeBattleParam__initialize", 
    "_FakeBattleParam__makeDescr", 
    "_initFromConfig", 
    "_initFromDescr", 
    "descr"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

### battle_modifiers_ext.battle_params.FakeBattleParam._FakeBattleParam__initialize

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeBattleParam._FakeBattleParam__makeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeBattleParam._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeBattleParam._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeBattleParam.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeClientParamData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FakeClientParamData__descr", 
    "_FakeClientParamData__getUseTypes", 
    "_FakeClientParamData__makeDescr", 
    "_initFromDescr", 
    "_readResName", 
    "_readUseTypes", 
    "descr"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.ClientParamData"
  ]
}

### battle_modifiers_ext.battle_params.FakeClientParamData._FakeClientParamData__getUseTypes

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeClientParamData._FakeClientParamData__makeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeClientParamData._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeClientParamData._readResName

- Kind: method
- Signature: (cls, techName, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "techName", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeClientParamData._readUseTypes

- Kind: method
- Signature: (cls, tName, physicalType, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "tName", 
      "physicalType", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.FakeClientParamData.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.battle_params.ModifierDomain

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

### battle_modifiers_ext.battle_params.ModifierScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BATTLE", 
    "CELL", 
    "CLIENT", 
    "FULL", 
    "HANGAR", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "POST_BATTLE"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### battle_modifiers_ext.battle_params.PhysicalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "DEGREES", 
    "DEGREES_PER_SECOND", 
    "DEVIATION", 
    "HIT_POINTS", 
    "HORSEPOWER", 
    "ID_TO_NAME", 
    "KILOMETERS_PER_HOUR", 
    "LOGIC", 
    "METERS", 
    "METERS_PER_SECOND", 
    "METER_PER_SECOND_SQUARED", 
    "MILLIMETERS", 
    "MINUTES", 
    "NAMES", 
    "NAME_TO_ID", 
    "PROBABILITY", 
    "RADIANS", 
    "RADIANS_PER_SECOND", 
    "SECONDS", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_params.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_params.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ftPath", 
      "xml"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "extensionsOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resourceID", 
      "recurse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.Serializable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initFromConfig", 
    "_initFromDescr", 
    "descr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_params.Serializable._initFromConfig

- Kind: method
- Signature: (self, source, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.Serializable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.Serializable._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.Serializable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.Serializable.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_params.Serializable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.Set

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
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### battle_modifiers_ext.battle_params.SoftException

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

### battle_modifiers_ext.battle_params.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.battle_params.Tuple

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

### battle_modifiers_ext.battle_params.UseType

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

### battle_modifiers_ext.battle_params._ERR_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.battle_params.init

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
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.readRestrictions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "config", 
      "paramId", 
      "allowedRestrictions"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.registerParamAppliers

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

### battle_modifiers_ext.battle_params.registerParamReaders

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
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_readers.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_params.viewitems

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

- battle_modifiers_ext.battle_params.BaseBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.BaseBattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BaseBattleParam — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BaseClientParamData — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParamStub — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParamStub._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParamStub — INHERITS → battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParamsCache — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParamsCache._BattleParamsCache__initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParamsCache — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParamsCache.get (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParamsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParam.readClientData (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParam.readDataType (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParam.readDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParam.readId (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.BattleParam.readScope (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam — INHERITS → battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_params.ClientDomain — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.ClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.ClientParamData._ClientParamData__readDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.ClientParamData._ClientParamData__readPhysicalType (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.ClientParamData._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.ClientParamData._readResName (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.ClientParamData._readUseTypes (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData — INHERITS → battle_modifiers_ext.battle_params.BaseClientParamData (Runtime class __bases__)
- battle_modifiers_ext.battle_params.DataType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.DefaultClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.DefaultClientParamData._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.DefaultClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.DefaultClientParamData._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.DefaultClientParamData — INHERITS → battle_modifiers_ext.battle_params.BaseClientParamData (Runtime class __bases__)
- battle_modifiers_ext.battle_params.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeBattleParam._FakeBattleParam__initialize (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeBattleParam._FakeBattleParam__makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeBattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeBattleParam._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeBattleParam.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam — INHERITS → battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_params.FakeClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeClientParamData._FakeClientParamData__getUseTypes (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeClientParamData._FakeClientParamData__makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeClientParamData._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeClientParamData._readResName (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeClientParamData._readUseTypes (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData — DECLARES_METHOD → battle_modifiers_ext.battle_params.FakeClientParamData.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData — INHERITS → battle_modifiers_ext.battle_params.ClientParamData (Runtime class __bases__)
- battle_modifiers_ext.battle_params.ModifierDomain — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.ModifierScope — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_params.PhysicalType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_params.ResMgr.addToCache (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_params.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_params.ResMgr.isInCache (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_params.ResMgr.openSection (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_params.ResMgr.purge (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_params.Serializable._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_params.Serializable._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_params.Serializable.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.Serializable — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- battle_modifiers_ext.battle_params.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.battle_params.UseType — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:39Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 59 relationships.
