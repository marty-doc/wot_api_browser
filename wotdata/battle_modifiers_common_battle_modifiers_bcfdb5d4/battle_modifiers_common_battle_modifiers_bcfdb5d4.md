# battle_modifiers_common.battle_modifiers runtime API

- Module: battle_modifiers_common.battle_modifiers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:34Z
- Symbols: 108
- Resources: 0

## Runtime symbols

### battle_modifiers_common.battle_modifiers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AOI", 
    "Any", 
    "BATTLE_MODIFIERS_TYPE", 
    "BattleModifiers", 
    "BattleParams", 
    "CONSTANTS_ORIGINAL", 
    "ConstantsSet", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DataSection", 
    "Dict", 
    "EXT_DATA_MODIFIERS_KEY", 
    "List", 
    "ModifierScope", 
    "ModifiersContext", 
    "Optional", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "absolute_import", 
    "getDevGlobalModifiers", 
    "object", 
    "viewitems", 
    "viewvalues"
  ]
}

### battle_modifiers_common.battle_modifiers.AOI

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

### battle_modifiers_common.battle_modifiers.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "31"
    ], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "31"
    ], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.BattleParams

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

### battle_modifiers_common.battle_modifiers.ConstantsSet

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

### battle_modifiers_common.battle_modifiers.DAMAGE_INTERPOLATION_DIST_FIRST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_modifiers_common.battle_modifiers.DAMAGE_INTERPOLATION_DIST_LAST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_modifiers_common.battle_modifiers.DataSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "asBinary", 
    "asBlob", 
    "asBool", 
    "asFloat", 
    "asInt", 
    "asInt64", 
    "asMatrix", 
    "asString", 
    "asVector2", 
    "asVector3", 
    "asVector4", 
    "asWideString", 
    "child", 
    "childName", 
    "cleanName", 
    "copy", 
    "copyToZip", 
    "createSection", 
    "createSectionFromString", 
    "deleteSection", 
    "getFirstIndex", 
    "has_key", 
    "insertSection", 
    "isAttribute", 
    "isNameClean", 
    "items", 
    "keys", 
    "name", 
    "parentSection", 
    "readBlob", 
    "readBool", 
    "readFloat", 
    "readFloats", 
    "readInt", 
    "readInt64", 
    "readInts", 
    "readMatrix", 
    "readString", 
    "readStrings", 
    "readVector2", 
    "readVector2s", 
    "readVector3", 
    "readVector3s", 
    "readVector4", 
    "readVector4s", 
    "readWideString", 
    "readWideStrings", 
    "references", 
    "rootSection", 
    "save", 
    "values", 
    "write", 
    "writeBlob", 
    "writeBool", 
    "writeFloat", 
    "writeFloats", 
    "writeInt", 
    "writeInt64", 
    "writeInts", 
    "writeMatrix", 
    "writeString", 
    "writeStrings", 
    "writeVector2", 
    "writeVector2s", 
    "writeVector3", 
    "writeVector3s", 
    "writeVector4", 
    "writeWideString", 
    "writeWideStrings", 
    "writewriteVector4sBlob"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### battle_modifiers_common.battle_modifiers.DataSection.asBinary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asBlob

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asBool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asInt64

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asVector2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asVector3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asVector4

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.asWideString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

child(self: ResMgr.DataSection, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "child(self: ResMgr.DataSection, arg0: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.childName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

childName(self: ResMgr.DataSection, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "childName(self: ResMgr.DataSection, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.cleanName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cleanName(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cleanName(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.copy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.copyToZip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copyToZip(self: ResMgr.DataSection) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copyToZip(self: ResMgr.DataSection) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.createSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSection(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSection(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.createSectionFromString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.deleteSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.getFirstIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "has_key(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.insertSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.isAttribute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.isNameClean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNameClean(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isNameClean(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.parentSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readVector4s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.readWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.references

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

### battle_modifiers_common.battle_modifiers.DataSection.rootSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: ResMgr.DataSection, path: unicode = u'') -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: ResMgr.DataSection, path: unicode = u'') -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writeWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.DataSection.writewriteVector4sBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_common.battle_modifiers.Dict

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

### battle_modifiers_common.battle_modifiers.EXT_DATA_MODIFIERS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_common.battle_modifiers.List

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

### battle_modifiers_common.battle_modifiers.ModifierScope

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

### battle_modifiers_common.battle_modifiers.ModifiersContext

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

### battle_modifiers_common.battle_modifiers.ModifiersContext.modificationCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_common.battle_modifiers.ModifiersContext"
}

### battle_modifiers_common.battle_modifiers.ModifiersContext.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_common.battle_modifiers.ModifiersContext"
}

### battle_modifiers_common.battle_modifiers.PIERCING_POWER_INTERPOLATION_DIST_FIRST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_modifiers_common.battle_modifiers.PIERCING_POWER_INTERPOLATION_DIST_LAST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_modifiers_common.battle_modifiers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_common.battle_modifiers.Tuple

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

### battle_modifiers_common.battle_modifiers.getDevGlobalModifiers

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
    "filename": "scripts/common/battle_modifiers_common/battle_modifiers.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.object

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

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

### battle_modifiers_common.battle_modifiers.object.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_common.battle_modifiers.object", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newobject.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_common.battle_modifiers.viewitems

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

### battle_modifiers_common.battle_modifiers.viewvalues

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

- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.descr (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.domain (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.get (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.getConstantsModification (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.getVehicleModification (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.haveDomain (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.haveScope (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.id (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.retrieveDescr (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.BattleModifiers.scope (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.ConstantsSet — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.child (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.childName (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.cleanName (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.copy (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.copyToZip (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.createSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.createSectionFromString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.deleteSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.getFirstIndex (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.has_key (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.insertSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.isNameClean (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.items (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.keys (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.parentSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readBlob (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readBool (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readFloat (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readFloats (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readInt (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readInt64 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readInts (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readMatrix (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readStrings (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readVector2 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readVector2s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readVector3 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readVector3s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readVector4 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readVector4s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readWideString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.readWideStrings (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.rootSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.save (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.values (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.write (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeBlob (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeBool (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeFloat (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeFloats (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeInt (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeInt64 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeInts (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeMatrix (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeStrings (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeVector2 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeVector2s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeVector3 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeVector3s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeVector4 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeWideString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writeWideStrings (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asBinary (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asBlob (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asBool (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asFloat (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asInt (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asInt64 (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asMatrix (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asString (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asVector2 (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asVector3 (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asVector4 (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.asWideString (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.isAttribute (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.name (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.DataSection.references (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.ModifierScope — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.ModifiersContext — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.ModifiersContext.modificationCtx (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.ModifiersContext — DECLARES_PROPERTY → battle_modifiers_common.battle_modifiers.ModifiersContext.modifiers (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.ModifiersContext — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.object — DECLARES_METHOD → battle_modifiers_common.battle_modifiers.object.next (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.object — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:34Z | runtime_introspection | Read-only REPL inventory: 108 symbols and 99 relationships.
