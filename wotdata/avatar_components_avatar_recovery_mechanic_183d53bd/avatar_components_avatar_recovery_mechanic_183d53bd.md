# avatar_components.avatar_recovery_mechanic runtime API

- Module: avatar_components.avatar_recovery_mechanic
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:44Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### avatar_components.avatar_recovery_mechanic

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AvatarRecoveryMechanic", 
    "BONUS_CAPS", 
    "BigWorld", 
    "CommandMapping", 
    "RM_STATE", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "partial"
  ]
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AvatarRecoveryMechanic__checkKey", 
    "_AvatarRecoveryMechanic__currentRevcoveryState", 
    "getLastRecoveryArgs", 
    "handleKey", 
    "notifyCancelled", 
    "notifyCannotStartRecovering", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic._AvatarRecoveryMechanic__checkKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "isFirstCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic._AvatarRecoveryMechanic__currentRevcoveryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.getLastRecoveryArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.notifyCancelled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.notifyCannotStartRecovering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.updateState

- Kind: method
- Signature: (self, activated, state, timerDuration, endOfTimer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "activated", 
      "state", 
      "timerDuration", 
      "endOfTimer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_recovery_mechanic.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_recovery_mechanic.BONUS_CAPS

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

### avatar_components.avatar_recovery_mechanic.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.BONUS_CAPS", 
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

### avatar_components.avatar_recovery_mechanic.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.BONUS_CAPS", 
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

### avatar_components.avatar_recovery_mechanic.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.BONUS_CAPS", 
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

### avatar_components.avatar_recovery_mechanic.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.BONUS_CAPS", 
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

### avatar_components.avatar_recovery_mechanic.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_recovery_mechanic.BONUS_CAPS", 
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

### avatar_components.avatar_recovery_mechanic.RM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NAMES", 
    "NOT_RECOVERING", 
    "PERMANENTLY_BLOCKED_FROM_RECOVERING", 
    "RECOVERING", 
    "RECOVERING_RESPAWNING", 
    "TEMPORARILY_BLOCKED_FROM_RECOVERING", 
    "TEMPORARILY_BLOCKED_RECOVER_TRY"
  ], 
  "bases": []
}

### avatar_components.avatar_recovery_mechanic.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_recovery_mechanic.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic._AvatarRecoveryMechanic__checkKey (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic._AvatarRecoveryMechanic__currentRevcoveryState (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.getLastRecoveryArgs (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.handleKey (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.notifyCancelled (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.notifyCannotStartRecovering (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.onBecomePlayer (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic.updateState (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_recovery_mechanic.BONUS_CAPS — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.BONUS_CAPS.check (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.BONUS_CAPS — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.BONUS_CAPS.checkAll (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.BONUS_CAPS — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.BONUS_CAPS.checkAny (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.BONUS_CAPS — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.BONUS_CAPS.get (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.BONUS_CAPS — DECLARES_METHOD → avatar_components.avatar_recovery_mechanic.BONUS_CAPS.init (Runtime class dictionary)
- avatar_components.avatar_recovery_mechanic.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_recovery_mechanic.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_recovery_mechanic — IMPORTS → BigWorld (Runtime module namespace reference)
- avatar_components.avatar_recovery_mechanic — IMPORTS → CommandMapping (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:44Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
