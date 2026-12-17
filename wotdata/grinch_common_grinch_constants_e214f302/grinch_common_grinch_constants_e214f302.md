# grinch_common.grinch_constants runtime API

- Module: grinch_common.grinch_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:58Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### grinch_common.grinch_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "ACTIONS_AWARDING_PROGRESS_POINTS", 
    "ACTIONS_AWARDING_PROGRESS_POINTS_REMAP", 
    "ACTION_AWARDING_GROUPING", 
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "ASSAULT_VEHICLE_TYPE", 
    "ATTACK_REASON", 
    "BATTLE_FEEDBACK_REASONS_AFTER_DEATH", 
    "BET", 
    "BattleEventTypeInfo", 
    "CAPTURABLE_BASE_MAP_GEOMETRY_ID", 
    "CARRIER_VEHICLE_TYPE", 
    "CLIENT_UNIT_CMD", 
    "CapturablePointNames", 
    "Configs", 
    "ConstInjector", 
    "DAMAGE_INFO_CODES_PER_ATTACK_REASON", 
    "DART_EXPIRABLE", 
    "DEFENDER_VEHICLE_TYPE", 
    "EXPLOSION_PARAMS", 
    "EventStates", 
    "FREEZER_EXPIRABLE", 
    "GRINCH_CAPTURABLE_POINT_COMPONENT", 
    "GRINCH_INVADER_COMPONENT", 
    "GRINCH_OCCUPANCY_COMPONENT_KEY", 
    "GameSeasonType", 
    "GrinchAbilities", 
    "GrinchClientArenaComponents", 
    "GrinchModeSelectorRewardID", 
    "GrinchOccupancyState", 
    "GrinchOwnershipState", 
    "GrinchShells", 
    "GrinchVehicleClasses", 
    "INVITATION_TYPE", 
    "MISSILE_ABILITY_EQUIPMENT_ID", 
    "MissileExplosionRaycast", 
    "MissileLauncherStatuses", 
    "NETWORK_TOLERANCE", 
    "PLAYER_TEAMS", 
    "PLAYER_VEHICLE_TYPES", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "ROSTER_TYPE", 
    "SONAR_EXPIRABLE", 
    "STATS_ACTION_TO_BET_INFO", 
    "SWITCHING_AREA_PERCENTAGE", 
    "StatsActions", 
    "TARGET_LOST_MARKER_DISABLE_ANIMATION_DELAY", 
    "TURRET_MINIMUM_ROTATION", 
    "TURRET_SPHERE_COLLIDER_RADIUS", 
    "Teams", 
    "UNIT_MGR_FLAGS", 
    "UnitBase", 
    "VEHICLE_MARKER_UPDATE_TIME", 
    "Y_CENTER_OFFSET_PERCENTAGE", 
    "absolute_import", 
    "arena_bonus_type_caps", 
    "constants", 
    "enum", 
    "grinchVehicleTypeToClass", 
    "namedtuple"
  ]
}

### grinch_common.grinch_constants.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.ASSAULT_VEHICLE_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "BASE_DEFENDER_BONUS", 
    "BLIZZARD_ABILITY", 
    "DART", 
    "MISSILE_DAMAGE", 
    "RAGE", 
    "REDIRECTED_DAMAGE", 
    "SLAVE_BOT_DAMAGED", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.BET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### grinch_common.grinch_constants.BET.packCrits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BET", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "critsCount", 
      "attackReasonID", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "127", 
      "False", 
      "16", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.BET.packDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BET", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "damage", 
      "attackReasonID", 
      "isBurst", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isRoleAction", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "127", 
      "False", 
      "16", 
      "False", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.BET.packVisibility

- Kind: method
- Signature: (isVisible, isDirect, isRoleAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BET", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isVisible", 
      "isDirect", 
      "isRoleAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.BET.unpackAttackReason

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.BET.unpackCrits

- Kind: method
- Signature: (packedCrits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedCrits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.BET.unpackDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.BET.unpackEntityDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.BET.unpackVisibility

- Kind: method
- Signature: (packedVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedVisibility"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.BattleEventTypeInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleEventTypeInfo(battleEventType, attackReason)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attackReason", 
    "battleEventType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch_common.grinch_constants.BattleEventTypeInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo", 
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

### grinch_common.grinch_constants.BattleEventTypeInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleEventTypeInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo", 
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

### grinch_common.grinch_constants.BattleEventTypeInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleEventTypeInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo", 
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

### grinch_common.grinch_constants.BattleEventTypeInfo.attackReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo"
}

### grinch_common.grinch_constants.BattleEventTypeInfo.battleEventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo"
}

### grinch_common.grinch_constants.CAPTURABLE_BASE_MAP_GEOMETRY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_common.grinch_constants.CARRIER_VEHICLE_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.CapturablePointNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CAPTURABLE_POINT_A", 
    "CAPTURABLE_POINT_B", 
    "CAPTURABLE_POINT_C"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_constants.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_common.grinch_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_constants.DART_EXPIRABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.DEFENDER_VEHICLE_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.EventStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLES_FINISH", 
    "ENDED", 
    "RESUME", 
    "START", 
    "SUSPEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_common.grinch_constants.FREEZER_EXPIRABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.GRINCH_CAPTURABLE_POINT_COMPONENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.GRINCH_INVADER_COMPONENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.GRINCH_OCCUPANCY_COMPONENT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.GameSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.GrinchAbilities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_constants.GrinchClientArenaComponents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "GRINCH_VISUAL_STATE_GO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_constants.GrinchModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ATTACHMENT_3D", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_common.grinch_constants.GrinchOccupancyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONTESTED", 
    "EMPTY", 
    "OCCUPIED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.GrinchOwnershipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAPTURED", 
    "NEUTRAL", 
    "READY_FOR_RECAPTURING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.GrinchShells

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SHELL_ASSAULT", 
    "SHELL_CARRIER", 
    "SHELL_SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_constants.GrinchVehicleClasses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ASSAULT", 
    "CARRIER", 
    "DEFENDER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.MISSILE_ABILITY_EQUIPMENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_common.grinch_constants.MissileExplosionRaycast

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CORE_SIZE", 
    "DEFAULT_EFFICIENCY", 
    "HARD_RADIUS", 
    "H_BORDERS", 
    "IS_ENABLED", 
    "MULTI_RAY_IMPACT", 
    "PENETRATION_THRESHOLD", 
    "RAYCAST_LIMIT", 
    "RESOLUTION", 
    "SINGLE_RAY_IMPACT", 
    "V_BORDERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_constants.MissileLauncherStatuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CANCEL_PREPARING", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.NETWORK_TOLERANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch_common.grinch_constants.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.SONAR_EXPIRABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.SWITCHING_AREA_PERCENTAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch_common.grinch_constants.StatsActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ALL_PRESENTS_DELIVERY", 
    "BASE_DEFENDER_BONUS", 
    "BIG_PRESENTS_DELIVERY", 
    "BIG_PRESENTS_THEFT", 
    "BIG_PRESENT_CARRIER_KILLED", 
    "CLOSE_RANGE_DAMAGE", 
    "DAMAGE", 
    "DAMAGE_TO_ASSAULT", 
    "DAMAGE_TO_TURRETS", 
    "DAMAGE_TO_VEHICLES_UNDER_SONAR", 
    "DAMAGE_VEHICLES_UNDER_DART", 
    "ENEMY_DETECTION", 
    "FROZEN_KILL", 
    "HEAL", 
    "HIT_ASSIST", 
    "KILL", 
    "KILL_VEHICLE_CARRIER", 
    "KILL_VEHICLE_DEFENDER", 
    "MINI_BASE_CAPTURE", 
    "MINI_BASE_RECAPTURE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "PRESENTS_DELIVERY", 
    "PRESENTS_PICKED_UP", 
    "PRESENTS_STEALTH_THEFT", 
    "PRESENTS_THEFT", 
    "PRESENT_CARRIER_KILLED", 
    "RAGE_DAMAGE", 
    "RAMMING", 
    "RAM_ABILITY_DAMAGE", 
    "SONAR_DAMAGE", 
    "STEALTH_DAMAGE", 
    "TURRET_DAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_common.grinch_constants.TARGET_LOST_MARKER_DISABLE_ANIMATION_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch_common.grinch_constants.TURRET_MINIMUM_ROTATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch_common.grinch_constants.TURRET_SPHERE_COLLIDER_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_common.grinch_constants.Teams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BOTS", 
    "CYAN", 
    "MGNT", 
    "NONE", 
    "YELL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.UNIT_MGR_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.VEHICLE_MARKER_UPDATE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch_common.grinch_constants.Y_CENTER_OFFSET_PERCENTAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch_common.grinch_constants.namedtuple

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

- grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS — INHERITS → arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.ATTACK_REASON — INHERITS → constants.ATTACK_REASON (Runtime class __bases__)
- grinch_common.grinch_constants.ATTACK_REASON — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.BET — DECLARES_METHOD → grinch_common.grinch_constants.BET.packCrits (Runtime class dictionary)
- grinch_common.grinch_constants.BET — DECLARES_METHOD → grinch_common.grinch_constants.BET.packDamage (Runtime class dictionary)
- grinch_common.grinch_constants.BET — DECLARES_METHOD → grinch_common.grinch_constants.BET.packVisibility (Runtime class dictionary)
- grinch_common.grinch_constants.BET — DECLARES_METHOD → grinch_common.grinch_constants.BET.unpackAttackReason (Runtime class dictionary)
- grinch_common.grinch_constants.BET — DECLARES_METHOD → grinch_common.grinch_constants.BET.unpackCrits (Runtime class dictionary)
- grinch_common.grinch_constants.BET — DECLARES_METHOD → grinch_common.grinch_constants.BET.unpackDamage (Runtime class dictionary)
- grinch_common.grinch_constants.BET — DECLARES_METHOD → grinch_common.grinch_constants.BET.unpackEntityDamage (Runtime class dictionary)
- grinch_common.grinch_constants.BET — DECLARES_METHOD → grinch_common.grinch_constants.BET.unpackVisibility (Runtime class dictionary)
- grinch_common.grinch_constants.BattleEventTypeInfo — DECLARES_METHOD → grinch_common.grinch_constants.BattleEventTypeInfo._asdict (Runtime class dictionary)
- grinch_common.grinch_constants.BattleEventTypeInfo — DECLARES_METHOD → grinch_common.grinch_constants.BattleEventTypeInfo._make (Runtime class dictionary)
- grinch_common.grinch_constants.BattleEventTypeInfo — DECLARES_METHOD → grinch_common.grinch_constants.BattleEventTypeInfo._replace (Runtime class dictionary)
- grinch_common.grinch_constants.BattleEventTypeInfo — DECLARES_PROPERTY → grinch_common.grinch_constants.BattleEventTypeInfo.attackReason (Runtime property descriptor)
- grinch_common.grinch_constants.BattleEventTypeInfo — DECLARES_PROPERTY → grinch_common.grinch_constants.BattleEventTypeInfo.battleEventType (Runtime property descriptor)
- grinch_common.grinch_constants.BattleEventTypeInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch_common.grinch_constants.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- grinch_common.grinch_constants.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.CapturablePointNames — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_common.grinch_constants.ConstInjector — DECLARES_METHOD → grinch_common.grinch_constants.ConstInjector._isEligible (Runtime class dictionary)
- grinch_common.grinch_constants.ConstInjector — DECLARES_METHOD → grinch_common.grinch_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch_common.grinch_constants.ConstInjector — DECLARES_METHOD → grinch_common.grinch_constants.ConstInjector.inject (Runtime class dictionary)
- grinch_common.grinch_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.EventStates — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_common.grinch_constants.GameSeasonType — INHERITS → constants.GameSeasonType (Runtime class __bases__)
- grinch_common.grinch_constants.GameSeasonType — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchAbilities — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchClientArenaComponents — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchOccupancyState — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchOwnershipState — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchShells — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchVehicleClasses — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.INVITATION_TYPE — INHERITS → constants.INVITATION_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.INVITATION_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.MissileExplosionRaycast — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.MissileLauncherStatuses — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.ROSTER_TYPE — INHERITS → UnitBase.ROSTER_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.ROSTER_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.StatsActions — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_common.grinch_constants.Teams — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.UNIT_MGR_FLAGS — INHERITS → UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- grinch_common.grinch_constants.UNIT_MGR_FLAGS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants — IMPORTS → UnitBase (Runtime module namespace reference)
- grinch_common.grinch_constants — IMPORTS → arena_bonus_type_caps (Runtime module namespace reference)
- grinch_common.grinch_constants — IMPORTS → constants (Runtime module namespace reference)
- grinch_common.grinch_constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:58Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 58 relationships.
