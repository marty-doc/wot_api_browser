# AvatarInputHandler runtime API

- Module: AvatarInputHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:50Z
- Symbols: 302
- Resources: 0

## Runtime symbols

### AvatarInputHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 111, 
  "attribute_names": [
    "AIH_COMMANDS_DESC_MAP", 
    "AIMING_MODE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_PERIOD", 
    "AimingSystems", 
    "ArcadeCamera", 
    "ArmorFlashlightControl", 
    "ArtyCamera", 
    "AvatarInputDebug", 
    "AvatarInputHandler", 
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "CommandMapping", 
    "ComponentController", 
    "ComponentDescriptor", 
    "DISABLE_CTRL_SWITCH_CAPS_MAP", 
    "DualGunCamera", 
    "DualGunController", 
    "DynamicCameraSettings", 
    "DynamicCameras", 
    "Event", 
    "FLRandomReserves", 
    "GUI_CTRL_MODE_FLAG", 
    "GUI_SETTINGS", 
    "GenericComponents", 
    "IAppLoader", 
    "INPUT_HANDLER_CFG", 
    "ISettingsCore", 
    "Input", 
    "InputLayer", 
    "Keys", 
    "LOG_CURRENT_EXCEPTION", 
    "MAP_CASE_MODES", 
    "MapCaseMode", 
    "Math", 
    "OVERWRITE_CTRLS_DESC_MAP", 
    "PostmortemDelay", 
    "PrebattleHighlightsCommandsSetup", 
    "PrebattleSetupsControl", 
    "RadarControl", 
    "RemoteCameraSender", 
    "ResMgr", 
    "RespawnDeathMode", 
    "SiegeModeControl", 
    "SiegeModeNotifier", 
    "SniperAimingSystem", 
    "SniperCamera", 
    "StrategicCamera", 
    "StrategicCamerasInterpolator", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "VehicleMechanicKeys", 
    "VehicleUpdateControl", 
    "VehicleUpgradePanelControl", 
    "VehiclesSelectionControlMode", 
    "VideoCamera", 
    "_ARTY_CTRL_TYPE", 
    "_BINDING_ID", 
    "_CONTROL_MODE_SWITCH_COOLDOWN", 
    "_CTRLS_DESC_MAP", 
    "_CTRLS_FIRST", 
    "_CTRL_MODE", 
    "_CTRL_MODES", 
    "_CTRL_TYPE", 
    "_DYNAMIC_CAMERAS", 
    "_FREE_AND_CHAT_SHORTCUT_CMD", 
    "_GUN_MARKER_FLAG", 
    "_GUN_MARKER_TYPE", 
    "_ShakeReason", 
    "_Targeting", 
    "_VertScreenshotCamera", 
    "_logger", 
    "absolute_import", 
    "addEmptyIfNotExits", 
    "aih_constants", 
    "aih_global_binding", 
    "cameras", 
    "collectPrebattleCtrlMode", 
    "commands", 
    "constants", 
    "control_modes", 
    "createDevCommandsControl", 
    "createMechanicControls", 
    "dependency", 
    "disableShotPointCache", 
    "division", 
    "functools", 
    "g_guiResetters", 
    "gui_event_dispatcher", 
    "gun_marker_ctrl", 
    "hasVehicleDescrMechanic", 
    "keys_handlers", 
    "kill_cam_camera", 
    "kill_cam_mode_helpers", 
    "kill_cam_modes", 
    "logging", 
    "math", 
    "player_notifications", 
    "remote_camera_sender", 
    "rotating_cursor_camera", 
    "royaleBonusCap", 
    "settings", 
    "spg_marker_helpers", 
    "steel_hunter_control_modes", 
    "twin_gun_camera", 
    "typing", 
    "vehicles_selection_mode", 
    "viewitems", 
    "viewvalues"
  ]
}

### AvatarInputHandler.AIMING_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS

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

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS", 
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

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS", 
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

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS", 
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

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS", 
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

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS", 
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

### AvatarInputHandler.ARENA_PERIOD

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

### AvatarInputHandler.ArmorFlashlightControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ArmorFlashlightControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.ArmorFlashlightControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ArmorFlashlightControl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/armor_flashlight_control.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_AvatarInputDebug__addAreaMarker", 
    "_AvatarInputDebug__addVehicleMarker", 
    "_AvatarInputDebug__bindAction", 
    "_AvatarInputDebug__breakLeftTrack", 
    "_AvatarInputDebug__breakRightTrack", 
    "_AvatarInputDebug__captureClosestBase", 
    "_AvatarInputDebug__damageDeviceAmmoBayHealth", 
    "_AvatarInputDebug__damageDeviceEngineHealth", 
    "_AvatarInputDebug__damageDeviceFuelTankHealth", 
    "_AvatarInputDebug__damageDeviceGunHealth", 
    "_AvatarInputDebug__destroySelf", 
    "_AvatarInputDebug__explode", 
    "_AvatarInputDebug__heal", 
    "_AvatarInputDebug__hotReload", 
    "_AvatarInputDebug__killEnemyTeam", 
    "_AvatarInputDebug__killEngine", 
    "_AvatarInputDebug__killTankman", 
    "_AvatarInputDebug__killTurret", 
    "_AvatarInputDebug__logTkillRatings", 
    "_AvatarInputDebug__makeScreenShot", 
    "_AvatarInputDebug__moveVehicle", 
    "_AvatarInputDebug__navigateTo", 
    "_AvatarInputDebug__pickup", 
    "_AvatarInputDebug__pickupRoll", 
    "_AvatarInputDebug__predicate", 
    "_AvatarInputDebug__reloadGun", 
    "_AvatarInputDebug__removeAllMarkers", 
    "_AvatarInputDebug__respawnVehicle", 
    "_AvatarInputDebug__setSignal", 
    "_AvatarInputDebug__startFire", 
    "_AvatarInputDebug__stun", 
    "_AvatarInputDebug__teleportToShotPoint", 
    "_AvatarInputDebug__toggleClientFilters", 
    "_AvatarInputDebug__toggleGuiVisibility", 
    "_AvatarInputDebug__togglePauseAI", 
    "_AvatarInputDebug__togglePiercingDebugPanel", 
    "_AvatarInputDebug__toggleShowServerMarker", 
    "_AvatarInputDebug__toggleTeleport", 
    "_player", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__addAreaMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__addVehicleMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__bindAction

- Kind: method
- Signature: (self, actionName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__breakLeftTrack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__breakRightTrack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__captureClosestBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceAmmoBayHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceEngineHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceFuelTankHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceGunHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__destroySelf

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__explode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__heal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__hotReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killEnemyTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killEngine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killTurret

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__logTkillRatings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__makeScreenShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__moveVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__navigateTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__pickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__pickupRoll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__predicate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__reloadGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__removeAllMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__respawnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__setSignal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__startFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__stun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__teleportToShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleClientFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleGuiVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__togglePauseAI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__togglePiercingDebugPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleShowServerMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleTeleport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug._player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

### AvatarInputHandler.AvatarInputDebug.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputDebug.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputDebug", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_input_debug.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.AvatarInputHandler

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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Kind: method
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__checkSections

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__constructComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler._readCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.activatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.ctrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.ctrlModeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.ctrls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.deactivatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.enableDynamicCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.enableHullLock

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.getAutorotation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.getKillerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.getMarkerPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.getTargeting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.handleAxisEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.isATSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.isControlModeChangeAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.isDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isDualGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isFlashBangAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isGuiVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isHullLockEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.isMagneticAimEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isObserverFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isSniperStabilized

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.isToControlModeSwitchEnabled

- Kind: method
- Signature: (cls, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.isTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.movingToRespawnBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.notifyCameraChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onControlModeChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onExplosionImpulse

- Kind: method
- Signature: (self, position, impulseValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onObserverControlModeChanged

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onProjectileHit

- Kind: method
- Signature: (self, position, caliber, sensitivity, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onSpecificImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onVehicleCollision

- Kind: method
- Signature: (self, vehicle, impactVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onVehicleDeath

- Kind: method
- Signature: (self, vehicle, exploded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.onVehicleShaken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.reloadDynamicSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.remoteCameraSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

### AvatarInputHandler.AvatarInputHandler.selectPlayer

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.setAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.setKillerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.showClientGunMarkers

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.showServerGunMarker

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.switchAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.updateClientGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.updateDualAccGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.updateServerGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.AvatarInputHandler.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AvatarInputHandler", 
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

### AvatarInputHandler.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### AvatarInputHandler.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.ComponentController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentController.addComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentController.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentController.removeComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentController.touchDescriptor

- Kind: method
- Signature: (self, descriptorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptorName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ComponentDescriptor__isIterable", 
    "_ComponentDescriptor__setValue"
  ], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

### AvatarInputHandler.ComponentDescriptor._ComponentDescriptor__isIterable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_descriptor.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.ComponentDescriptor._ComponentDescriptor__setValue

- Kind: method
- Signature: (self, instance, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ComponentDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "instance", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_descriptor.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DualGunController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "cancelShootKeyEvent", 
    "handleKeyEvent", 
    "isShotLocked", 
    "updateChargeState"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.DualGunController.cancelShootKeyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DualGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DualGunController.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DualGunController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DualGunController.isShotLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DualGunController"
}

### AvatarInputHandler.DualGunController.updateChargeState

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DualGunController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameraSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DynamicCameraSettings__readRange", 
    "getGunImpulse", 
    "getSensitivityToImpulse", 
    "settings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameraSettings._DynamicCameraSettings__readRange

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameraSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameraSettings.getGunImpulse

- Kind: method
- Signature: (self, caliber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameraSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "caliber"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameraSettings.getSensitivityToImpulse

- Kind: method
- Signature: (self, vehicleMass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameraSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleMass"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameraSettings.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameraSettings"
}

### AvatarInputHandler.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### AvatarInputHandler.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.FLRandomReserves

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_FLRandomReserves__FIRST_RESERVE_INDEX", 
    "_FLRandomReserves__SECOND_RESERVE_INDEX", 
    "_FLRandomReserves__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.FLRandomReserves.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.FLRandomReserves", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/fl_random_reserves.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.GUI_CTRL_MODE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.GUI_SETTINGS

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

### AvatarInputHandler.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.INPUT_HANDLER_CFG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarInputHandler.ISettingsCore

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

### AvatarInputHandler.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

### AvatarInputHandler.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

### AvatarInputHandler.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

### AvatarInputHandler.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

### AvatarInputHandler.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

### AvatarInputHandler.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.ISettingsCore", 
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

### AvatarInputHandler.InputLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  AVATAR_INPUT_LAYER

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AVATAR_INPUT_LAYER", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AvatarInputHandler.InputLayer.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.InputLayer"
}

### AvatarInputHandler.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.PrebattleHighlightsCommandsSetup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.PrebattleHighlightsCommandsSetup.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PrebattleHighlightsCommandsSetup", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/prebattle_highlights_control.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.PrebattleSetupsControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.PrebattleSetupsControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PrebattleSetupsControl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/prebattle_setups_control.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RadarControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RadarControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.RadarControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RadarControl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/radar_control.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RemoteCameraSender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RemoteCameraSender__sendCameraData", 
    "destroy"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.RemoteCameraSender._RemoteCameraSender__sendCameraData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RemoteCameraSender", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/remote_camera_sender.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RemoteCameraSender.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RemoteCameraSender", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/remote_camera_sender.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SiegeModeControl__CANT_SWITCH_ERRORS", 
    "_SiegeModeControl__onSiegeStateChanged", 
    "_SiegeModeControl__sessionProvider", 
    "_SiegeModeControl__switchSiegeMode", 
    "destroy", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.SiegeModeControl._SiegeModeControl__onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeControl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/siege_mode_control.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeControl._SiegeModeControl__switchSiegeMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeControl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/siege_mode_control.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeControl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeControl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/siege_mode_control.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeControl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/siege_mode_control.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getSoundNotifications", 
    "construct", 
    "destroy", 
    "notifySiegeModeChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.SiegeModeNotifier._getSoundNotifications

- Kind: method
- Signature: (typeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/notifier.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeNotifier.construct

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/notifier.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeNotifier.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/notifier.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeNotifier.notifySiegeModeChanged

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/notifier.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeNotifier.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/notifier.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SiegeModeNotifier.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/notifier.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.SniperAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getHullLockSetting", 
    "getShotPoint", 
    "getStabilizerSettings", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "hullLockSetting", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setHullLockSetting", 
    "setStabilizerSettings", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

### AvatarInputHandler.SniperAimingSystem.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.enableAutoRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.enableHorizontalStabilizerRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.forceFullStabilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.getHullLockSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getHullLockSetting() -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getHullLockSetting() -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.getStabilizerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStabilizerSettings() -> Tuple[bool, bool]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getStabilizerSettings() -> Tuple[bool, bool]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

### AvatarInputHandler.SniperAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.resetIdealDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.setHullLockSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setHullLockSetting(arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setHullLockSetting(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.setStabilizerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setStabilizerSettings(arg0: bool, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setStabilizerSettings(arg0: bool, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.SniperAimingSystem.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

### AvatarInputHandler.SniperAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.SniperAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.SniperAimingSystem, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.TRIGGER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VehicleUpdateControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_VehicleUpdateControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.VehicleUpdateControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehicleUpdateControl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/vehicle_upgrade_control.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehicleUpgradePanelControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_VehicleUpgradePanelControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.VehicleUpgradePanelControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehicleUpgradePanelControl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/vehicle_upgrade_control.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclesSelectionControlMode__dynamicObjectsCache", 
    "_VehiclesSelectionControlMode__guiSessionProvider", 
    "_VehiclesSelectionControlMode__onArenaPeriodChanged", 
    "_VehiclesSelectionControlMode__onLockedState", 
    "_VehiclesSelectionControlMode__updateArenaPeriod", 
    "alwaysReceiveKeyEvents", 
    "camera", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "moveCameraToDefault", 
    "onRecreateDevice"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onArenaPeriodChanged

- Kind: method
- Signature: (self, period, periodEndTime, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__updateArenaPeriod

- Kind: method
- Signature: (self, period, periodEndTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

### AvatarInputHandler.VehiclesSelectionControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode.moveCameraToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VehiclesSelectionControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/vehicles_selection_mode.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler._ARTY_CTRL_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler._BINDING_ID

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

### AvatarInputHandler._CONTROL_MODE_SWITCH_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler._CTRLS_FIRST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarInputHandler._CTRL_MODE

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

### AvatarInputHandler._CTRL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler._GUN_MARKER_FLAG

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

### AvatarInputHandler._GUN_MARKER_TYPE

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

### AvatarInputHandler._ShakeReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler._Targeting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "detach", 
    "enable", 
    "getTargetEntity", 
    "isEnabled", 
    "onRecreateDevice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler._Targeting.detach

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler._Targeting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler._Targeting.enable

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler._Targeting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler._Targeting.getTargetEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler._Targeting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler._Targeting.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler._Targeting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler._Targeting.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler._Targeting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler._VertScreenshotCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "enable", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler._VertScreenshotCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler._VertScreenshotCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler._VertScreenshotCamera.enable

- Kind: method
- Signature: (self, doEnable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler._VertScreenshotCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doEnable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler._VertScreenshotCamera.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler._VertScreenshotCamera"
}

### AvatarInputHandler._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### AvatarInputHandler.addEmptyIfNotExits

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.collectPrebattleCtrlMode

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.createDevCommandsControl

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
    "filename": "scripts/client/AvatarInputHandler/commands/dev_commands_control.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.createMechanicControls

- Kind: function
- Signature: (vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/mechanic_controls/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.disableShotPointCache

- Kind: function
- Signature: (f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "f"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/__init__.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.royaleBonusCap

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.viewitems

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

### AvatarInputHandler.viewvalues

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

- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- AvatarInputHandler.ArmorFlashlightControl — DECLARES_METHOD → AvatarInputHandler.ArmorFlashlightControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.ArmorFlashlightControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__addAreaMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__addVehicleMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__bindAction (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__breakLeftTrack (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__breakRightTrack (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__captureClosestBase (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceAmmoBayHealth (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceEngineHealth (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceFuelTankHealth (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceGunHealth (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__destroySelf (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__explode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__heal (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__hotReload (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killEnemyTeam (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killEngine (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killTankman (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killTurret (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__logTkillRatings (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__makeScreenShot (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__moveVehicle (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__navigateTo (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__pickup (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__pickupRoll (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__predicate (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__reloadGun (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__removeAllMarkers (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__respawnVehicle (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__setSignal (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__startFire (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__stun (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__teleportToShotPoint (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleClientFilters (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleGuiVisibility (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__togglePauseAI (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__togglePiercingDebugPanel (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleShowServerMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleTeleport (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug.start (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_METHOD → AvatarInputHandler.AvatarInputDebug.stop (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputDebug._player (Runtime property descriptor)
- AvatarInputHandler.AvatarInputDebug — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler._readCfg (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.getTargeting (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.prerequisites (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.start (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.stop (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_METHOD → AvatarInputHandler.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.ctrl (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.ctrls (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isATSPG (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isDetached (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isDualGun (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isSPG (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isStarted (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — DECLARES_PROPERTY → AvatarInputHandler.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- AvatarInputHandler.AvatarInputHandler — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.ComponentController — DECLARES_METHOD → AvatarInputHandler.ComponentController.activate (Runtime class dictionary)
- AvatarInputHandler.ComponentController — DECLARES_METHOD → AvatarInputHandler.ComponentController.addComponent (Runtime class dictionary)
- AvatarInputHandler.ComponentController — DECLARES_METHOD → AvatarInputHandler.ComponentController.deactivate (Runtime class dictionary)
- AvatarInputHandler.ComponentController — DECLARES_METHOD → AvatarInputHandler.ComponentController.destroy (Runtime class dictionary)
- AvatarInputHandler.ComponentController — DECLARES_METHOD → AvatarInputHandler.ComponentController.registerComponent (Runtime class dictionary)
- AvatarInputHandler.ComponentController — DECLARES_METHOD → AvatarInputHandler.ComponentController.removeComponent (Runtime class dictionary)
- AvatarInputHandler.ComponentController — DECLARES_METHOD → AvatarInputHandler.ComponentController.reset (Runtime class dictionary)
- AvatarInputHandler.ComponentController — DECLARES_METHOD → AvatarInputHandler.ComponentController.touchDescriptor (Runtime class dictionary)
- AvatarInputHandler.ComponentController — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.ComponentDescriptor — DECLARES_METHOD → AvatarInputHandler.ComponentDescriptor._ComponentDescriptor__isIterable (Runtime class dictionary)
- AvatarInputHandler.ComponentDescriptor — DECLARES_METHOD → AvatarInputHandler.ComponentDescriptor._ComponentDescriptor__setValue (Runtime class dictionary)
- AvatarInputHandler.ComponentDescriptor — INHERITS → components_base.auto_properties.AutoProperty (Runtime class __bases__)
- AvatarInputHandler.DualGunController — DECLARES_METHOD → AvatarInputHandler.DualGunController.cancelShootKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DualGunController — DECLARES_METHOD → AvatarInputHandler.DualGunController.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DualGunController — DECLARES_METHOD → AvatarInputHandler.DualGunController.updateChargeState (Runtime class dictionary)
- AvatarInputHandler.DualGunController — DECLARES_PROPERTY → AvatarInputHandler.DualGunController.isShotLocked (Runtime property descriptor)
- AvatarInputHandler.DualGunController — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.DynamicCameraSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameraSettings._DynamicCameraSettings__readRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameraSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameraSettings.getGunImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameraSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameraSettings.getSensitivityToImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameraSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameraSettings.settings (Runtime property descriptor)
- AvatarInputHandler.DynamicCameraSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.Event — DECLARES_METHOD → AvatarInputHandler.Event.clear (Runtime class dictionary)
- AvatarInputHandler.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- AvatarInputHandler.FLRandomReserves — DECLARES_METHOD → AvatarInputHandler.FLRandomReserves.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.FLRandomReserves — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.GUI_CTRL_MODE_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.attachCursor (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.changeSpace (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.createBattle (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.createLobby (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.destroyBattle (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.destroyLobby (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.detachCursor (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.fini (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.getApp (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.getAppStateID (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.getDefBattleApp (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.getSpaceID (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.getWaitingWorker (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.handleKey (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.init (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.showLobby (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.switchAccountEntity (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — DECLARES_METHOD → AvatarInputHandler.IAppLoader.syncCursor (Runtime class dictionary)
- AvatarInputHandler.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.InputLayer — DECLARES_PROPERTY → AvatarInputHandler.InputLayer.name (Runtime property descriptor)
- AvatarInputHandler.InputLayer — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.PrebattleHighlightsCommandsSetup — DECLARES_METHOD → AvatarInputHandler.PrebattleHighlightsCommandsSetup.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.PrebattleHighlightsCommandsSetup — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.PrebattleSetupsControl — DECLARES_METHOD → AvatarInputHandler.PrebattleSetupsControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.PrebattleSetupsControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.RadarControl — DECLARES_METHOD → AvatarInputHandler.RadarControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.RadarControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.RemoteCameraSender — DECLARES_METHOD → AvatarInputHandler.RemoteCameraSender._RemoteCameraSender__sendCameraData (Runtime class dictionary)
- AvatarInputHandler.RemoteCameraSender — DECLARES_METHOD → AvatarInputHandler.RemoteCameraSender.destroy (Runtime class dictionary)
- AvatarInputHandler.RemoteCameraSender — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.SiegeModeControl — DECLARES_METHOD → AvatarInputHandler.SiegeModeControl._SiegeModeControl__onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.SiegeModeControl — DECLARES_METHOD → AvatarInputHandler.SiegeModeControl._SiegeModeControl__switchSiegeMode (Runtime class dictionary)
- AvatarInputHandler.SiegeModeControl — DECLARES_METHOD → AvatarInputHandler.SiegeModeControl.destroy (Runtime class dictionary)
- AvatarInputHandler.SiegeModeControl — DECLARES_METHOD → AvatarInputHandler.SiegeModeControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.SiegeModeControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.SiegeModeNotifier._getSoundNotifications (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.SiegeModeNotifier.construct (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.SiegeModeNotifier.destroy (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.SiegeModeNotifier.notifySiegeModeChanged (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.SiegeModeNotifier.start (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.SiegeModeNotifier.stop (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.getHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.getStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.setHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.setStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.SniperAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.SniperAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.SniperAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.SniperAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.SniperAimingSystem — INHERITS → BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VehicleUpdateControl — DECLARES_METHOD → AvatarInputHandler.VehicleUpdateControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VehicleUpdateControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.VehicleUpgradePanelControl — DECLARES_METHOD → AvatarInputHandler.VehicleUpgradePanelControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VehicleUpgradePanelControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onArenaPeriodChanged (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onLockedState (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__updateArenaPeriod (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode.moveCameraToDefault (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.VehiclesSelectionControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode — DECLARES_PROPERTY → AvatarInputHandler.VehiclesSelectionControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.VehiclesSelectionControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler._BINDING_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler._CTRL_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler._CTRL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler._GUN_MARKER_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler._GUN_MARKER_TYPE — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler._ShakeReason — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler._Targeting — DECLARES_METHOD → AvatarInputHandler._Targeting.detach (Runtime class dictionary)
- AvatarInputHandler._Targeting — DECLARES_METHOD → AvatarInputHandler._Targeting.enable (Runtime class dictionary)
- AvatarInputHandler._Targeting — DECLARES_METHOD → AvatarInputHandler._Targeting.getTargetEntity (Runtime class dictionary)
- AvatarInputHandler._Targeting — DECLARES_METHOD → AvatarInputHandler._Targeting.isEnabled (Runtime class dictionary)
- AvatarInputHandler._Targeting — DECLARES_METHOD → AvatarInputHandler._Targeting.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler._Targeting — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler._VertScreenshotCamera — DECLARES_METHOD → AvatarInputHandler._VertScreenshotCamera.destroy (Runtime class dictionary)
- AvatarInputHandler._VertScreenshotCamera — DECLARES_METHOD → AvatarInputHandler._VertScreenshotCamera.enable (Runtime class dictionary)
- AvatarInputHandler._VertScreenshotCamera — DECLARES_PROPERTY → AvatarInputHandler._VertScreenshotCamera.isEnabled (Runtime property descriptor)
- AvatarInputHandler._VertScreenshotCamera — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.DynamicCameras (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.DynamicCameras.ArtyCamera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.DynamicCameras.DualGunCamera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.DynamicCameras.SniperCamera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.DynamicCameras.StrategicCamera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.DynamicCameras.kill_cam_camera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.DynamicCameras.twin_gun_camera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.MapCaseMode (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.PostmortemDelay (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.RespawnDeathMode (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.StrategicCamerasInterpolator (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.VideoCamera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.commands (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.control_modes (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.keys_handlers (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.kill_cam_mode_helpers (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.kill_cam_modes (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.player_notifications (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.remote_camera_sender (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.rotating_cursor_camera (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.spg_marker_helpers (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.steel_hunter_control_modes (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → AvatarInputHandler.vehicles_selection_mode (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → CGF (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → GenericComponents (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → Input (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → Keys (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → ResMgr (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → TriggersManager (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → aih_constants (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → constants (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → functools (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:50Z | runtime_introspection | Read-only REPL inventory: 302 symbols and 332 relationships.
