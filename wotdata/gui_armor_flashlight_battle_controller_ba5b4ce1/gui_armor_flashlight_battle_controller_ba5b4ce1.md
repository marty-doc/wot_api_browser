# gui.armor_flashlight.battle_controller runtime API

- Module: gui.armor_flashlight.battle_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:43Z
- Symbols: 378
- Resources: 0

## Runtime symbols

### gui.armor_flashlight.battle_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ArmorFlashlight", 
    "ArmorFlashlightBattleController", 
    "ArmorFlashlightHideReason", 
    "AvatarInputHandler", 
    "BATTLE_CTRL_ID", 
    "BINDING_ID", 
    "BigWorld", 
    "BitmaskHelper", 
    "CGF", 
    "CROSSHAIR_VIEW_ID", 
    "CTRL_MODE_NAME", 
    "GRAPHICS", 
    "GUN_MARKER_FLAG", 
    "GUN_MARKER_TYPE", 
    "GUN_PIERCING", 
    "IArenaLoadController", 
    "IArmorFlashlightBattleController", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "POST_PROCESSING_QUALITY", 
    "SETTINGS_TRIGGER_CHANGES", 
    "SHELL_TYPES_INDICES", 
    "VALID_CTRL_MODES", 
    "Vector3", 
    "Vehicle", 
    "_collisionIsBad", 
    "_inputIsBad", 
    "_logger", 
    "aih_global_binding", 
    "armor_flashlight", 
    "avatar_getter", 
    "computePiercingPowerAtDist", 
    "dependency", 
    "getAllMatInfos", 
    "getConfig", 
    "getShellImpactParams", 
    "isFeatureEnabled", 
    "isPlayerAvatar", 
    "logging", 
    "typing"
  ]
}

### gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS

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

### gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS", 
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

### gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS", 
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

### gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS", 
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

### gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS", 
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

### gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS", 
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

### gui.armor_flashlight.battle_controller.ArmorFlashlight

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COLOR_SCHEMA", 
    "ENABLED", 
    "FILL", 
    "OPACITY", 
    "RESOLUTION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility", 
    "_hide", 
    "_onArenaVehicleKilled", 
    "_onCrosshairViewChanged", 
    "_onSettingsChanged", 
    "_resolveTargetTank", 
    "_setSettings", 
    "_setShootingParams", 
    "_startFlashlight", 
    "_stopFlashlight", 
    "_subscribeToBattleSessionEvents", 
    "_unsubscribeFromBattleSessionEvents", 
    "_updateVisibilityState", 
    "addHideReason", 
    "clientMarkerDataProvider", 
    "getControllerID", 
    "gunMarkersFlags", 
    "removeHideReason", 
    "serverMarkerDataProvider", 
    "sessionProvider", 
    "settingsCore", 
    "spaceLoadCompleted", 
    "stopControl", 
    "toggle", 
    "zoomFactor"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController"
  ]
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason", 
      "numVehiclesAffected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._resolveTargetTank

- Kind: method
- Signature: (self, appearing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appearing"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._setShootingParams

- Kind: method
- Signature: (self, hitPoint, direction, gunAimingCircleSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hitPoint", 
      "direction", 
      "gunAimingCircleSize"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._startFlashlight

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._stopFlashlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._subscribeToBattleSessionEvents

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._unsubscribeFromBattleSessionEvents

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._updateVisibilityState

- Kind: method
- Signature: (self, markerType, gunMarkerState, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "gunMarkerState"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.addHideReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.removeHideReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.toggle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ArmorFlashlightHideReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HE_ROCKET_AIMING_MODE", 
    "USER_HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DEFAULT_AIH_WORLD_ID", 
    "_AvatarInputHandler__adjustImpulse", 
    "_AvatarInputHandler__aimOffset", 
    "_AvatarInputHandler__canReceiveServerGunMarker", 
    "_AvatarInputHandler__checkSections", 
    "_AvatarInputHandler__constructComponents", 
    "_AvatarInputHandler__ctrlModeName", 
    "_AvatarInputHandler__identifyVehicleType", 
    "_AvatarInputHandler__isModeSwitchInPrebattlePossible", 
    "_AvatarInputHandler__onArenaStarted", 
    "_AvatarInputHandler__onRecreateDevice", 
    "_AvatarInputHandler__onSettingsChanged", 
    "_AvatarInputHandler__onVehicleMatrixBindingChanged", 
    "_AvatarInputHandler__setInitialControlMode", 
    "_AvatarInputHandler__setupCtrls", 
    "_DYNAMIC_CAMERAS_ENABLED_KEY", 
    "_readCfg", 
    "activatePostmortem", 
    "appLoader", 
    "ctrl", 
    "ctrlModeName", 
    "ctrls", 
    "deactivatePostmortem", 
    "dualGunControl", 
    "enableDynamicCamera", 
    "enableHullLock", 
    "getAimingMode", 
    "getAutorotation", 
    "getDeathReason", 
    "getDesiredShotPoint", 
    "getKillerVehicleID", 
    "getMarkerPoint", 
    "getTargeting", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isATSPG", 
    "isAllowToSwitchPositionOrFPV", 
    "isCameraDynamic", 
    "isControlModeChangeAllowed", 
    "isDetached", 
    "isDualGun", 
    "isFlashBangAllowed", 
    "isGuiVisible", 
    "isHullLockEnabled", 
    "isMagneticAimEnabled", 
    "isObserverFPV", 
    "isSPG", 
    "isSniperStabilized", 
    "isStarted", 
    "isToControlModeSwitchEnabled", 
    "isTwinGun", 
    "movingToRespawnBase", 
    "notifyCameraChanged", 
    "onControlModeChanged", 
    "onExplosionImpulse", 
    "onMinimapClicked", 
    "onObserverControlModeChanged", 
    "onProjectileHit", 
    "onSpecificImpulse", 
    "onVehicleCollision", 
    "onVehicleDeath", 
    "onVehicleShaken", 
    "prerequisites", 
    "reloadDynamicSettings", 
    "remoteCameraSender", 
    "selectPlayer", 
    "setAimingMode", 
    "setAutorotation", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setKillerVehicleID", 
    "setObservedVehicle", 
    "settingsCore", 
    "showClientGunMarkers", 
    "showServerGunMarker", 
    "siegeModeControl", 
    "siegeModeNotifier", 
    "start", 
    "stop", 
    "switchAutorotation", 
    "updateClientGunMarker", 
    "updateDualAccGunMarker", 
    "updateServerGunMarker", 
    "updateShootingStatus"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "components_base.component_controller.ComponentController"
  ]
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Kind: method
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "impulseDir", 
      "impulseValue", 
      "camera", 
      "impulsePosition", 
      "vehicleSensitivity", 
      "impulseReason"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__checkSections

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__constructComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1456, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStatic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler._readCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.activatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrlModeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.deactivatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.enableDynamicCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enable", 
      "useHorizontalStabilizer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.enableHullLock

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getAutorotation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreAimingMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getKillerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getMarkerPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getTargeting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.handleAxisEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isATSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isControlModeChangeAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isDualGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isFlashBangAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isGuiVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isHullLockEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isMagneticAimEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isObserverFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isSniperStabilized

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isToControlModeSwitchEnabled

- Kind: method
- Signature: (cls, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.movingToRespawnBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.notifyCameraChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onControlModeChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/__init__.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onExplosionImpulse

- Kind: method
- Signature: (self, position, impulseValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "impulseValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onObserverControlModeChanged

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onProjectileHit

- Kind: method
- Signature: (self, position, caliber, sensitivity, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "caliber", 
      "sensitivity", 
      "isOwnShot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onSpecificImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulse", 
      "specificCtrl"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleCollision

- Kind: method
- Signature: (self, vehicle, impactVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "impactVelocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleDeath

- Kind: method
- Signature: (self, vehicle, exploded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "exploded"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleShaken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicle", 
      "shakeReason", 
      "impulsePosition", 
      "impulseDir", 
      "caliber", 
      "sensitivity"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1.0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.reloadDynamicSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.remoteCameraSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.selectPlayer

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bValue", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setKillerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "killerVehicleID", 
      "deathReasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.showClientGunMarkers

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.showServerGunMarker

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.switchAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.updateClientGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.updateDualAccGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.updateServerGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.AvatarInputHandler.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canShoot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.BINDING_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AIM_OFFSET", 
    "CLIENT_GUN_MARKER_DATA_PROVIDER", 
    "CLIENT_GUN_MARKER_STATE", 
    "CLIENT_SPG_GUN_MARKER_DATA_PROVIDER", 
    "CTRL_MODE_NAME", 
    "DUAL_ACC_GUN_MARKER_DATA_PROVIDER", 
    "DUAL_ACC_GUN_MARKER_STATE", 
    "GUN_MARKERS_FLAGS", 
    "MULTI_GUN_COLLISIONS", 
    "RANGE", 
    "SERVER_GUN_MARKER_DATA_PROVIDER", 
    "SERVER_GUN_MARKER_STATE", 
    "SERVER_SPG_GUN_MARKER_DATA_PROVIDER", 
    "SPG_SHOTS_INDICATOR_STATE", 
    "STRATEGIC_CAMERA", 
    "ZOOM_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "bitIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.GRAPHICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.armor_flashlight.battle_controller.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.GUN_MARKER_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.armor_flashlight.battle_controller.GUN_MARKER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.armor_flashlight.battle_controller.GUN_PIERCING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.armor_flashlight.battle_controller.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.armor_flashlight.battle_controller.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addHideReason", 
    "removeHideReason", 
    "toggle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.addHideReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.removeHideReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/interfaces.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.toggle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/interfaces.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.battle_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

### gui.armor_flashlight.battle_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

### gui.armor_flashlight.battle_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

### gui.armor_flashlight.battle_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

### gui.armor_flashlight.battle_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

### gui.armor_flashlight.battle_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.POST_PROCESSING_QUALITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.armor_flashlight.battle_controller.Vector3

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

### gui.armor_flashlight.battle_controller.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

### gui.armor_flashlight.battle_controller.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

### gui.armor_flashlight.battle_controller.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

### gui.armor_flashlight.battle_controller.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

### gui.armor_flashlight.battle_controller.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### gui.armor_flashlight.battle_controller.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

### gui.armor_flashlight.battle_controller.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

### gui.armor_flashlight.battle_controller.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

### gui.armor_flashlight.battle_controller.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

### gui.armor_flashlight.battle_controller.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 148, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "speed", 
      "maxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "logger", 
      "msg"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appearance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDeadStarted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "energy", 
      "destrMaxHealth", 
      "hitPoint", 
      "surfNormal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "energy", 
      "effectIdx", 
      "hitPoint", 
      "normal", 
      "isTrackCollision", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "addedExtras", 
      "removedExtras"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "chunkID", 
      "itemIndex", 
      "matKind", 
      "itemFilename", 
      "itemScale", 
      "vehSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraName", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPoint", 
      "endPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleObj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "partIndex", 
      "matKind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contextName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "movementDir", 
      "rotationDir", 
      "handbrakeFired"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dualGunIndex", 
      "switchTimes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "applied"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraIndex", 
      "hitPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "newHealth", 
      "oldHealth", 
      "attackerID", 
      "attackReasonID", 
      "attackReasonExtID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "z"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "energy", 
      "point", 
      "normal", 
      "miscFlags", 
      "damage", 
      "destrEffectIdx", 
      "destrMaxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vID", 
      "compactDescr", 
      "outfitCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_None"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mode", 
      "fireballVolume", 
      "projectedTurretSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "hitPos", 
      "collisionEffectName", 
      "collisionNormal", 
      "isTracks", 
      "damageFactor", 
      "impulse", 
      "pcEnergy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "collisionVehicle", 
      "", 
      "False", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "attackerID", 
      "center", 
      "effectsIndex", 
      "damage", 
      "damageFactor", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "attackerID", 
      "hitPoints", 
      "effectsIndex", 
      "prefabEffIndex", 
      "damage", 
      "damageFactor", 
      "lastMaterialIsShield", 
      "shellVelocity", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "energy", 
      "speedDiff", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "burstCount", 
      "currentGuns", 
      "shellType", 
      "isPredictedShot"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectsIndex", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pos", 
      "delta_spd", 
      "energy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isTakesAim", 
      "beamMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller._collisionIsBad

- Kind: function
- Signature: (collision, myTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "collision", 
      "myTeam"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller._inputIsBad

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/battle_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.armor_flashlight.battle_controller.computePiercingPowerAtDist

- Kind: function
- Signature: (piercingPowerDescription, dist, maxDist, piercingMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "piercingPowerDescription", 
      "dist", 
      "maxDist", 
      "piercingMultiplier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/gun_marker_ctrl.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.getAllMatInfos

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/utils.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.getConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.getShellImpactParams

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

### gui.armor_flashlight.battle_controller.isFeatureEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/config.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.battle_controller.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._hide (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onArenaVehicleKilled (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onCrosshairViewChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onSettingsChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._resolveTargetTank (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._setSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._setShootingParams (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._startFlashlight (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._stopFlashlight (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._subscribeToBattleSessionEvents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._unsubscribeFromBattleSessionEvents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._updateVisibilityState (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.addHideReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.getControllerID (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.removeHideReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.spaceLoadCompleted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.stopControl (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.toggle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — INHERITS → gui.armor_flashlight.interfaces.IArmorFlashlightBattleController (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.ArmorFlashlightHideReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.ArmorFlashlight — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.start (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.stop (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_METHOD → gui.armor_flashlight.battle_controller.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.AvatarInputHandler — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.BINDING_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.add (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.remove (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — DECLARES_METHOD → gui.armor_flashlight.battle_controller.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.GRAPHICS — DECLARES_METHOD → gui.armor_flashlight.battle_controller.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.GRAPHICS — DECLARES_METHOD → gui.armor_flashlight.battle_controller.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.GRAPHICS — DECLARES_METHOD → gui.armor_flashlight.battle_controller.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.GUN_MARKER_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.GUN_MARKER_TYPE — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.IArenaLoadController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.addHideReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.removeHideReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.toggle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_METHOD → gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.init (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_METHOD → gui.armor_flashlight.battle_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.ISettingsCore.options (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.angle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.cross2D (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.distSqrTo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.distTo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.dot (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.flatDistTo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.getVector (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.isFinite (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.isZero (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.list (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.normalise (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.scale (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.set (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.setPitchYaw (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.setVector (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.signedAngle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vector3.tuple (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vector3.isReference (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vector3.length (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vector3.lengthSquared (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vector3.pitch (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vector3.x (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vector3.y (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vector3.yaw (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vector3.z (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.addCameraCollider (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.addModel (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.collideSegmentExt (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.delModel (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.drawEdge (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getAimParams (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getBounds (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getDescr (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getExtraHitPoint (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getGunBurstParams (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getMasterVehID (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getMatinfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getOptionalDevices (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getServerGunAngles (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getSpeed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getStunInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.getVseContextInstance (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.isAlive (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.isOnFire (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onArenaDestroyed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onDestroy (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onEnterWorld (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onExtraHitted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onHealthChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onLeaveWorld (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onPushed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onStaticCollision (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.onVehiclePickup (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.refreshNationalVoice (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.reload (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.removeCameraCollider (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.removeEdge (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.resetProperties (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.respawnVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_burnoutLevel (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_damageStickers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_disabledSwitches (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_dotEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_engineMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_enhancements (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_health (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_isCrewActive (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_isHidden (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_isStrafing (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_perks (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_publicInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_remoteCamera (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_setups (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_setupsIndexes (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_siegeState (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_steeringAngles (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_stunInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_vehPostProgression (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_wheelsScroll (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.set_wheelsState (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.show (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.showCollisionEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.showDamageFromShot (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.showRammingEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.showShooting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.showSplashHitEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.startGUIVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.startVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.stopGUIVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.stopVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.turnoffThrottle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.updateLaserSight (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.updateStunInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_METHOD → gui.armor_flashlight.battle_controller.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.activeGunIndexes (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.battleModifiers (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.dualGunIndex (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.events (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.hasMovingFlags (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.hasSpeedometer (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isEnteringWorld (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isMainMultiGun (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isPlayerTeam (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isScout (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isTurretDetached (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.label (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.maxHealth (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.speedInfo (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.twinGunIndexes (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.typeCompDescr (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — DECLARES_PROPERTY → gui.armor_flashlight.battle_controller.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- gui.armor_flashlight.battle_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.armor_flashlight.battle_controller — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller — IMPORTS → CGF (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller — IMPORTS → armor_flashlight (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:43Z | runtime_introspection | Read-only REPL inventory: 378 symbols and 378 relationships.
