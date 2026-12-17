# gui.battle_control.arena_visitor runtime API

- Module: gui.battle_control.arena_visitor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:53Z
- Symbols: 238
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_visitor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleModifiers", 
    "BattleParams", 
    "BigWorld", 
    "GUI_SETTINGS", 
    "IArenaVisitor", 
    "IClientArenaVisitor", 
    "QUEUE_TYPE", 
    "TEAMS_IN_ARENA", 
    "VISIBILITY", 
    "_ArenaBonusTypeVisitor", 
    "_ArenaExtraDataVisitor", 
    "_ArenaGuiTypeVisitor", 
    "_ArenaModifiersVisitor", 
    "_ArenaTypeSkeleton", 
    "_ArenaTypeVisitor", 
    "_ArenaVehiclesVisitor", 
    "_BONUS_TYPE", 
    "_CAPS", 
    "_ClientArenaSkeleton", 
    "_ClientArenaVisitor", 
    "_GUI_TYPE", 
    "_GUI_TYPE_LABEL", 
    "_PERIOD", 
    "_getClientArena", 
    "absolute_import", 
    "catch_attribute_exception", 
    "createByArena", 
    "createByAvatar", 
    "createSkeleton", 
    "functools", 
    "getArenaImage", 
    "lrange", 
    "typing", 
    "weakref", 
    "win_points"
  ]
}

### gui.battle_control.arena_visitor.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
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
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### gui.battle_control.arena_visitor.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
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
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.BattleParams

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

### gui.battle_control.arena_visitor.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.battle_control.arena_visitor.IArenaVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_visitor.IArenaVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "bonus", 
    "clear", 
    "extra", 
    "getArenaBonusType", 
    "getArenaExtraData", 
    "getArenaGuiType", 
    "getArenaIcon", 
    "getArenaModifiers", 
    "getArenaPeriod", 
    "getArenaPeriodAdditionalInfo", 
    "getArenaPeriodEndTime", 
    "getArenaPeriodLength", 
    "getArenaPositions", 
    "getArenaStatistics", 
    "getArenaSubscription", 
    "getArenaType", 
    "getArenaUniqueID", 
    "getArenaVehicles", 
    "getComponentSystem", 
    "getRoundLength", 
    "getTeamSpawnPoints", 
    "getTeamSpawnPointsIterator", 
    "getVehicleCircularAoiRadius", 
    "getVisibilityMaxRadius", 
    "getVisibilityMinRadius", 
    "gui", 
    "hasBattleNotifier", 
    "hasCommendationsMessages", 
    "hasDogTag", 
    "hasDynSquads", 
    "hasGameEndMessage", 
    "hasHealthBar", 
    "hasLiveTags", 
    "hasPlayerGroups", 
    "hasPointsOfInterest", 
    "hasRage", 
    "hasRespawns", 
    "hasW2gtTag", 
    "isArenaFogOfWarEnabled", 
    "isArenaInWaiting", 
    "isArenaLeaveAllowed", 
    "isBattleEndWarningEnabled", 
    "isEnableExternalRespawn", 
    "isSoloTeam", 
    "modifiers", 
    "type", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaExtraData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subdir"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPositions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getComponentSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getRoundLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getTeamSpawnPoints

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getTeamSpawnPointsIterator

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getVehicleCircularAoiRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getVisibilityMaxRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.getVisibilityMinRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasBattleNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasCommendationsMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasDynSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasGameEndMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasHealthBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasLiveTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasPlayerGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasPointsOfInterest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasRage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasRespawns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasW2gtTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaFogOfWarEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaInWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaLeaveAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.isBattleEndWarningEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.isEnableExternalRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.isSoloTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

### gui.battle_control.arena_visitor.IClientArenaVisitor.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

### gui.battle_control.arena_visitor.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_control.arena_visitor.TEAMS_IN_ARENA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

### gui.battle_control.arena_visitor.VISIBILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MAX_RADIUS", 
    "MIN_RADIUS"
  ], 
  "bases": []
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_bonusType", 
    "_specificOverrides", 
    "canTakeSquadXP", 
    "clear", 
    "hasAnyBonusCap", 
    "hasBattleNotifier", 
    "hasBonusCap", 
    "hasCommendationsMessages", 
    "hasCustomAllyDamageEffect", 
    "hasDestructibleEntities", 
    "hasDogTag", 
    "hasGameEndMessage", 
    "hasHealthBar", 
    "hasInBattleUpgrade", 
    "hasLiveTags", 
    "hasPlayerRanks", 
    "hasPointsOfInterest", 
    "hasRage", 
    "hasSectors", 
    "hasStepRepairPoints", 
    "hasSwitchSetups", 
    "hasW2gtTag", 
    "isDynSquadsSupported", 
    "isFriendlyFireMode", 
    "isSquadSupported"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.canTakeSquadXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasAnyBonusCap

- Kind: method
- Signature: (self, *caps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasBattleNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusCap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasCommendationsMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasCustomAllyDamageEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasDestructibleEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasGameEndMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasHealthBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasInBattleUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasLiveTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasPlayerRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasPointsOfInterest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasRage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasSectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasStepRepairPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasSwitchSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasW2gtTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isDynSquadsSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isFriendlyFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isSquadSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_extra", 
    "clear", 
    "getValue", 
    "isGfHudMechanicEnabled", 
    "isLowLevelBattle", 
    "isMapsInDevelopmentEnabled", 
    "queueType"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isGfHudMechanicEnabled

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isLowLevelBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isMapsInDevelopmentEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.queueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor"
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_guiType", 
    "clear", 
    "getLabel", 
    "guiType", 
    "hasLabel", 
    "isBattleChatSupported", 
    "isBattleRoyale", 
    "isEpicBattle", 
    "isEpicRandomBattle", 
    "isEventBattle", 
    "isInEpicRange", 
    "isMapbox", 
    "isMapsTraining", 
    "isNonDesertionArena", 
    "isRandomBattle", 
    "isRankedBattle", 
    "isStrongholdRange", 
    "isTrainingBattle", 
    "isWinback"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.guiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.hasLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isBattleChatSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isBattleRoyale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEpicRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEventBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isInEpicRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isMapbox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isMapsTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isNonDesertionArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isRankedBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isStrongholdRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isTrainingBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isWinback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaModifiersVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_modifiers", 
    "_shellData", 
    "clear", 
    "getConstantsModification"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

### gui.battle_control.arena_visitor._ArenaModifiersVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaModifiersVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaModifiersVisitor.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaModifiersVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaTypeSkeleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battleCountdownTimerSound", 
    "battleEndWarningAppearTime", 
    "battleEndWarningDuration", 
    "battleEndingSoonTime", 
    "boundingBox", 
    "controlPoints", 
    "flagAbsorptionPoints", 
    "flagSpawnPoints", 
    "gameplayName", 
    "geometryName", 
    "id", 
    "maxTeamsInArena", 
    "minimap", 
    "minimapLayers", 
    "name", 
    "overviewmap", 
    "repairPoints", 
    "resourcePoints", 
    "roundLength", 
    "soloTeamNumbers", 
    "squadTeamNumbers", 
    "teamBasePositions", 
    "teamLowLevelSpawnPoints", 
    "teamSpawnPoints", 
    "vehicleCamouflageKind", 
    "winPointsSettings", 
    "wwmusicSetup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_arenaType", 
    "clear", 
    "getBattleEndWarningAppearTime", 
    "getBattleEndWarningDuration", 
    "getBattleEndingSoonTime", 
    "getBoundingBox", 
    "getControlPoints", 
    "getControlPointsIterator", 
    "getCountdownTimerSound", 
    "getGamePlayName", 
    "getGeometryName", 
    "getID", 
    "getMaxTeamsOnArena", 
    "getMinimapLayers", 
    "getMinimapTexture", 
    "getName", 
    "getOverviewMapTexture", 
    "getSoloTeamNumbers", 
    "getSquadTeamNumbers", 
    "getTeamBasePositions", 
    "getTeamBasePositionsIterator", 
    "getTeamLowLevelSpawnPoints", 
    "getTeamSpawnPoints", 
    "getTeamsOnArenaRange", 
    "getTypeRoundLength", 
    "getVehicleCamouflageKind", 
    "getWWmusicSetup", 
    "getWinPointsCAP", 
    "getWinPointsCosts", 
    "getWinPointsSettings", 
    "isSoloTeam", 
    "isSquadTeam"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndWarningAppearTime

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndWarningDuration

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndingSoonTime

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getBoundingBox

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getControlPoints

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getControlPointsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getCountdownTimerSound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getGamePlayName

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getGeometryName

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getMaxTeamsOnArena

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getMinimapLayers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getMinimapTexture

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getName

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getOverviewMapTexture

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getSoloTeamNumbers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getSquadTeamNumbers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamBasePositions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamBasePositionsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamLowLevelSpawnPoints

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamSpawnPoints

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamsOnArenaRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTypeRoundLength

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getVehicleCamouflageKind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getWWmusicSetup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsCAP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsCosts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSolo", 
      "forVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.isSoloTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaTypeVisitor.isSquadTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaVehiclesVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_vehicles", 
    "clear", 
    "getVehicleExtras", 
    "getVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

### gui.battle_control.arena_visitor._ArenaVehiclesVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaVehiclesVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaVehiclesVisitor.getVehicleExtras

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaVehiclesVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ArenaVehiclesVisitor.getVehicleInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ArenaVehiclesVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_control.arena_visitor._CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 193, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### gui.battle_control.arena_visitor._CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaSkeleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "arenaType", 
    "arenaUniqueID", 
    "battleModifiers", 
    "bonusCapsOverrides", 
    "bonusType", 
    "componentSystem", 
    "extraData", 
    "guiType", 
    "isFogOfWarEnabled", 
    "period", 
    "periodAdditionalInfo", 
    "periodEndTime", 
    "periodLength", 
    "positions", 
    "statistics", 
    "vehicles", 
    "viewPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_visitor._ClientArenaVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "_arena", 
    "_bonus", 
    "_canSubscribe", 
    "_extra", 
    "_gui", 
    "_modifiers", 
    "_type", 
    "_vehicles", 
    "bonus", 
    "clear", 
    "createByArena", 
    "createSkeleton", 
    "extra", 
    "getArenaBonusCapsOverrides", 
    "getArenaBonusType", 
    "getArenaExtraData", 
    "getArenaGuiType", 
    "getArenaIcon", 
    "getArenaModifiers", 
    "getArenaPeriod", 
    "getArenaPeriodAdditionalInfo", 
    "getArenaPeriodEndTime", 
    "getArenaPeriodLength", 
    "getArenaPositions", 
    "getArenaStatistics", 
    "getArenaSubscription", 
    "getArenaType", 
    "getArenaUniqueID", 
    "getArenaVehicles", 
    "getArenaViewPoints", 
    "getComponentSystem", 
    "getRoundLength", 
    "getTeamSpawnPoints", 
    "getTeamSpawnPointsIterator", 
    "getVehicleCircularAoiRadius", 
    "getVisibilityMaxRadius", 
    "getVisibilityMinRadius", 
    "gui", 
    "hasBattleNotifier", 
    "hasCommendationsMessages", 
    "hasDestructibleEntities", 
    "hasDogTag", 
    "hasDynSquads", 
    "hasGameEndMessage", 
    "hasHealthBar", 
    "hasLiveTags", 
    "hasPlayerGroups", 
    "hasPlayerRanks", 
    "hasPointsOfInterest", 
    "hasRage", 
    "hasRespawns", 
    "hasSectors", 
    "hasStepRepairPoints", 
    "hasW2gtTag", 
    "isArenaFogOfWarEnabled", 
    "isArenaInWaiting", 
    "isArenaLeaveAllowed", 
    "isBattleEndWarningEnabled", 
    "isEnableExternalRespawn", 
    "isSoloTeam", 
    "modifiers", 
    "type", 
    "vehicles"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IClientArenaVisitor"
  ]
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.createByArena

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arena"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.createSkeleton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "arenaType", 
      "guiType", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaBonusCapsOverrides

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaBonusType

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaExtraData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaGuiType

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subdir"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaModifiers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriod

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodAdditionalInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodEndTime

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodLength

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPositions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaStatistics

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaType

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaUniqueID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaVehicles

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaViewPoints

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getComponentSystem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getRoundLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getTeamSpawnPoints

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getTeamSpawnPointsIterator

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getVehicleCircularAoiRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getVisibilityMaxRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.getVisibilityMinRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasBattleNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasCommendationsMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasDestructibleEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasDynSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasGameEndMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasHealthBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasLiveTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasPlayerGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasPlayerRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasPointsOfInterest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasRage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasRespawns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasSectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasStepRepairPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasW2gtTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaFogOfWarEnabled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaInWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaLeaveAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.isBattleEndWarningEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.isEnableExternalRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.isSoloTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

### gui.battle_control.arena_visitor._ClientArenaVisitor.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

### gui.battle_control.arena_visitor._GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_control.arena_visitor._GUI_TYPE_LABEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

### gui.battle_control.arena_visitor._PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.battle_control.arena_visitor._getClientArena

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.catch_attribute_exception

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_visitor.createByArena

- Kind: function
- Signature: (arena=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arena"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.createByAvatar

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.createSkeleton

- Kind: function
- Signature: (arenaType=, guiType=0, bonusType=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "arenaType", 
      "guiType", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.getArenaImage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "geometryName", 
      "subdir"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_visitor.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers._initFromConfig (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers._initFromDescr (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.descr (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.domain (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.get (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.getConstantsModification (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.getVehicleModification (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.haveDomain (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.haveScope (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.id (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.retrieveDescr (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — DECLARES_METHOD → gui.battle_control.arena_visitor.BattleModifiers.scope (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- gui.battle_control.arena_visitor.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- gui.battle_control.arena_visitor.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- gui.battle_control.arena_visitor.IArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IArenaVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor.IArenaVisitor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaExtraData (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaGuiType (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaIcon (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaModifiers (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriod (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodAdditionalInfo (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodEndTime (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodLength (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPositions (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaStatistics (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaSubscription (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaType (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaVehicles (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getComponentSystem (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getRoundLength (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getTeamSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getTeamSpawnPointsIterator (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getVehicleCircularAoiRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getVisibilityMaxRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.getVisibilityMinRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasBattleNotifier (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasCommendationsMessages (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasDogTag (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasDynSquads (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasGameEndMessage (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasHealthBar (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasLiveTags (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasPlayerGroups (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasPointsOfInterest (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasRage (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasRespawns (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.hasW2gtTag (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaFogOfWarEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaInWaiting (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaLeaveAllowed (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.isBattleEndWarningEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.isEnableExternalRespawn (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor.IClientArenaVisitor.isSoloTeam (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor.IClientArenaVisitor.bonus (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor.IClientArenaVisitor.extra (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor.IClientArenaVisitor.gui (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor.IClientArenaVisitor.modifiers (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor.IClientArenaVisitor.type (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor.IClientArenaVisitor.vehicles (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.canTakeSquadXP (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasAnyBonusCap (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasBattleNotifier (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasBonusCap (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasCommendationsMessages (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasCustomAllyDamageEffect (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasDestructibleEntities (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasDogTag (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasGameEndMessage (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasHealthBar (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasInBattleUpgrade (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasLiveTags (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasPlayerRanks (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasPointsOfInterest (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasRage (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasSectors (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasStepRepairPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasSwitchSetups (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasW2gtTag (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isDynSquadsSupported (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isFriendlyFireMode (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isSquadSupported (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor — INHERITS → gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaExtraDataVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaExtraDataVisitor.getValue (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isGfHudMechanicEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isLowLevelBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isMapsInDevelopmentEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor._ArenaExtraDataVisitor.queueType (Runtime property descriptor)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor — INHERITS → gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.getLabel (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.hasLabel (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isBattleChatSupported (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isBattleRoyale (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEpicBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEpicRandomBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEventBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isInEpicRange (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isMapbox (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isMapsTraining (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isNonDesertionArena (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isRandomBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isRankedBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isStrongholdRange (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isTrainingBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isWinback (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.guiType (Runtime property descriptor)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor — INHERITS → gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaModifiersVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaModifiersVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaModifiersVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaModifiersVisitor.getConstantsModification (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaModifiersVisitor — INHERITS → gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaTypeSkeleton — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndWarningAppearTime (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndWarningDuration (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndingSoonTime (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getBoundingBox (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getControlPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getControlPointsIterator (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getCountdownTimerSound (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getGamePlayName (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getGeometryName (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getID (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getMaxTeamsOnArena (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getMinimapLayers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getMinimapTexture (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getName (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getOverviewMapTexture (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getSoloTeamNumbers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getSquadTeamNumbers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamBasePositions (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamBasePositionsIterator (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamLowLevelSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamsOnArenaRange (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getTypeRoundLength (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getVehicleCamouflageKind (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getWWmusicSetup (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsCAP (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsCosts (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsSettings (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.isSoloTeam (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaTypeVisitor.isSquadTeam (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor — INHERITS → gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaVehiclesVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaVehiclesVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaVehiclesVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaVehiclesVisitor.getVehicleExtras (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaVehiclesVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ArenaVehiclesVisitor.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaVehiclesVisitor — INHERITS → gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._CAPS — DECLARES_METHOD → gui.battle_control.arena_visitor._CAPS.check (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS — DECLARES_METHOD → gui.battle_control.arena_visitor._CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS — DECLARES_METHOD → gui.battle_control.arena_visitor._CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS — DECLARES_METHOD → gui.battle_control.arena_visitor._CAPS.get (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS — DECLARES_METHOD → gui.battle_control.arena_visitor._CAPS.init (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaSkeleton — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.createByArena (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.createSkeleton (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaBonusCapsOverrides (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaExtraData (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaGuiType (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaIcon (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaModifiers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriod (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodAdditionalInfo (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodEndTime (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodLength (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPositions (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaStatistics (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaSubscription (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaType (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaVehicles (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaViewPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getComponentSystem (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getRoundLength (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getTeamSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getTeamSpawnPointsIterator (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getVehicleCircularAoiRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getVisibilityMaxRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.getVisibilityMinRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasBattleNotifier (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasCommendationsMessages (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasDestructibleEntities (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasDogTag (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasDynSquads (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasGameEndMessage (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasHealthBar (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasLiveTags (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasPlayerGroups (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasPlayerRanks (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasPointsOfInterest (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasRage (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasRespawns (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasSectors (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasStepRepairPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.hasW2gtTag (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaFogOfWarEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaInWaiting (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaLeaveAllowed (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.isBattleEndWarningEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.isEnableExternalRespawn (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_METHOD → gui.battle_control.arena_visitor._ClientArenaVisitor.isSoloTeam (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor._ClientArenaVisitor.bonus (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor._ClientArenaVisitor.extra (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor._ClientArenaVisitor.gui (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor._ClientArenaVisitor.modifiers (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor._ClientArenaVisitor.type (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor — DECLARES_PROPERTY → gui.battle_control.arena_visitor._ClientArenaVisitor.vehicles (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor — INHERITS → skeletons.gui.battle_session.IClientArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor.catch_attribute_exception — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.battle_control.arena_visitor — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.arena_visitor — IMPORTS → functools (Runtime module namespace reference)
- gui.battle_control.arena_visitor — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.arena_visitor — IMPORTS → weakref (Runtime module namespace reference)
- gui.battle_control.arena_visitor — IMPORTS → win_points (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:53Z | runtime_introspection | Read-only REPL inventory: 238 symbols and 229 relationships.
