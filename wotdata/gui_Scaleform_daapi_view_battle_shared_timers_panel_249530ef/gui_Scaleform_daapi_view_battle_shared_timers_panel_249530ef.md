# gui.Scaleform.daapi.view.battle.shared.timers_panel runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.timers_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:33Z
- Symbols: 299
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.timers_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AvatarInputHandler", 
    "BATTLE_NOTIFICATIONS_TIMER_COLORS", 
    "BATTLE_NOTIFICATIONS_TIMER_LINKAGES", 
    "BattleReplay", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CROSSHAIR_VIEW_ID", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "INGAME_GUI", 
    "MethodsRules", 
    "PythonTimer", 
    "R", 
    "SoundGroups", 
    "TimerComponent", 
    "TimersPanel", 
    "TimersPanelMeta", 
    "VEHICLE_VIEW_STATE", 
    "VehicleMechanicKeys", 
    "_ActionScriptTimer", 
    "_ActionScriptTimerMixin", 
    "_BaseTimersCollection", 
    "_MAX_DISPLAYED_SECONDARY_STATUS_TIMERS", 
    "_ON_VEHICLE_CONTROLLING_UPDATE", 
    "_PythonTimer", 
    "_PythonTimerMixin", 
    "_RegularStackTimersCollection", 
    "_RegularTimersCollection", 
    "_ReplayStackTimersCollection", 
    "_ReplayTimersCollection", 
    "_SECONDARY_TIMERS", 
    "_StackTimersCollection", 
    "_TIMERS_PRIORITY", 
    "_TIMER_STATES", 
    "_TimersCollection", 
    "_VERTICAL_SHIFT_WITH_AUTOLOADER_IN_SNIPER_MODE", 
    "_hideTimerView", 
    "_logger", 
    "_mapping", 
    "_showTimerView", 
    "absolute_import", 
    "almostEqual", 
    "avatar_getter", 
    "backport", 
    "cmp", 
    "defaultdict", 
    "dependency", 
    "g_replayEvents", 
    "gui_event_dispatcher", 
    "hasVehicleDescrMechanic", 
    "isAutoReloadGun", 
    "logging", 
    "math", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Kind: method
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__checkSections

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__constructComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._readCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.activatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrlModeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.deactivatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.enableDynamicCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.enableHullLock

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getAutorotation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getKillerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getMarkerPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getTargeting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleAxisEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isATSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isControlModeChangeAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isDualGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isFlashBangAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isGuiVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isHullLockEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isMagneticAimEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isObserverFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isSniperStabilized

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isToControlModeSwitchEnabled

- Kind: method
- Signature: (cls, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.movingToRespawnBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.notifyCameraChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onControlModeChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onExplosionImpulse

- Kind: method
- Signature: (self, position, impulseValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onObserverControlModeChanged

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onProjectileHit

- Kind: method
- Signature: (self, position, caliber, sensitivity, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onSpecificImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleCollision

- Kind: method
- Signature: (self, vehicle, impactVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleDeath

- Kind: method
- Signature: (self, vehicle, exploded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleShaken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.reloadDynamicSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.remoteCameraSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.selectPlayer

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setKillerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.showClientGunMarkers

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.showServerGunMarker

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.switchAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateClientGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateDualAccGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateServerGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.BATTLE_NOTIFICATIONS_TIMER_COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CUSTOM", 
    "GRAY", 
    "GREEN", 
    "GREEN_DISABLED", 
    "LIGHT_BLUE", 
    "ORANGE", 
    "ORANGE_WARNING", 
    "RED", 
    "WHITE", 
    "YELLOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.BATTLE_NOTIFICATIONS_TIMER_LINKAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "AIRSTRIKE_ICON", 
    "BATTLE_ROYALE_COUNTER_TIMER_UI", 
    "BATTLE_ROYALE_DESTROY_TIMER_UI", 
    "BATTLE_ROYALE_TIMER_UI", 
    "BERSERKER_ICON", 
    "BLOCKED_ICON", 
    "COMP7_AGGRESSIVE_DETECTION_ICON", 
    "COMP7_ALLY_SUPPORT_ICON", 
    "COMP7_AOE_HEAL_ICON", 
    "COMP7_AOE_INSPIRE_ICON", 
    "COMP7_BERSERK_ICON", 
    "COMP7_CONCENTRATION_ICON", 
    "COMP7_HUNTER_ICON", 
    "COMP7_ILLUMINATION_FLARE_ICON", 
    "COMP7_JUGGERNAUT_ICON", 
    "COMP7_MARCH_ICON", 
    "COMP7_RISKY_ATTACK_HEAL_ICON", 
    "COMP7_RISKY_ATTACK_ICON", 
    "COMP7_SNIPER_ICON", 
    "COMP7_SURE_SHOT_ICON", 
    "CORRODING_SHOT_ICON", 
    "DAMAGING_DEATHZONE_ICON", 
    "DAMAGING_DEATHZONE_ICON_CN", 
    "DAMAGING_SMOKE_ICON", 
    "DANGER_ICON", 
    "DEATHZONE_ICON", 
    "DEATHZONE_ICON_CN", 
    "DESTROY_TIMER_DANGER_ZONE", 
    "DESTROY_TIMER_DANGER_ZONE_SMALL", 
    "DESTROY_TIMER_UI", 
    "DROWN_ICON", 
    "ENEMY_SMOKE_ICON", 
    "EVENTWARNING_ICON", 
    "FIRE_CIRCLE_ICON", 
    "FIRE_ICON", 
    "GAS_DRAFT_ICON", 
    "GRINCH_DANGER_ICON", 
    "GRINCH_DART_STUN_MARK_ICON", 
    "GRINCH_FLARE_MARK_ICON", 
    "GRINCH_INTERRUPTED_HEALING_ICON", 
    "GRINCH_MISSILE_ICON", 
    "GRINCH_WARNING_ICON", 
    "HALF_OVERTURNED_ICON", 
    "HEAL_ICON_FRONTLINE", 
    "HEAL_POINT_ICON", 
    "HP_RESTORE_ON_DAMAGE_ICON", 
    "INSPIRE_ICON", 
    "INSPIRE_SOURCE_ICON", 
    "ORANGE_ZONE_ICON_CONTENT", 
    "OVERTURNED_GREEN_ICON", 
    "OVERTURNED_ICON", 
    "POI_GREEN_ARTILLERY_ICON", 
    "POI_GREEN_ARTILLERY_SMALL_ICON", 
    "POI_GREEN_ILLUMINATION_FLARE_ICON", 
    "POI_GREEN_ILLUMINATION_FLARE_SMALL_ICON", 
    "POI_GREEN_RECON_ICON", 
    "POI_GREEN_RECON_SMALL_ICON", 
    "POI_MAIN_TIMER_UI", 
    "POI_ORANGE_ARTILLERY_ICON", 
    "POI_ORANGE_ARTILLERY_SMALL_ICON", 
    "POI_ORANGE_CROSS_ICON", 
    "POI_ORANGE_CROSS_SMALL_ICON", 
    "POI_ORANGE_ILLUMINATION_FLARE_ICON", 
    "POI_ORANGE_ILLUMINATION_FLARE_SMALL_ICON", 
    "POI_ORANGE_RECON_ICON", 
    "POI_ORANGE_RECON_SMALL_ICON", 
    "POI_SECONDARY_TIMER_UI", 
    "POI_TIMER_UI", 
    "RECOVERY_ICON", 
    "RECOVERY_ICON_CONTENT", 
    "RECOVERY_ZONE_ICON", 
    "RESUPPLY_TIMER_SMALL_UI", 
    "RESUPPLY_TIMER_UI", 
    "SECONDARY_TIMER_UI", 
    "SHIELD_ICON", 
    "SHOT_PASSION_ICON", 
    "SMOKE_ICON", 
    "STATUS_NOTIFICATION_TIMER", 
    "STEALTH_ICON", 
    "STEALTH_INACTIVE_ICON", 
    "STUN_ICON", 
    "TARGET_DESIGNATOR_ICON", 
    "THUNDER_STRIKE_ICON", 
    "UNDER_FIRE_ICON", 
    "WARNING_ICON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.CROSSHAIR_VIEW_ID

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1091, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_finishTime", 
    "_hideView", 
    "_secondInRow", 
    "_showView", 
    "_startTick", 
    "_startTime", 
    "_stopTick", 
    "_totalTime", 
    "_typeID", 
    "_viewID", 
    "_viewObject", 
    "clear", 
    "finishTime", 
    "hide", 
    "show", 
    "totalTime", 
    "typeID", 
    "viewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._hideView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._showView

- Kind: method
- Signature: (self, isBubble)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBubble"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBubble"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.totalTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.typeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.viewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_TimersPanel__hasOverlappingMechanic", 
    "_TimersPanel__hideAll", 
    "_TimersPanel__initData", 
    "_TimersPanel__onCameraChanged", 
    "_TimersPanel__onCrosshairViewChanged", 
    "_TimersPanel__onVehicleControlling", 
    "_TimersPanel__playDeathZoneSound", 
    "_TimersPanel__playStunSoundIfNeed", 
    "_TimersPanel__setFireInVehicle", 
    "_TimersPanel__setVehicleInMapDeathZone", 
    "_TimersPanel__setVehicleInWaringZone", 
    "_TimersPanel__showCaptureBlockTimer", 
    "_TimersPanel__showStunTimer", 
    "_TimersPanel__showTargetDesignatorSpottedWarningTimer", 
    "_TimersPanel__stopSound", 
    "_TimersPanel__updateDangerZoneWarningNotification", 
    "_TimersPanel__updateHealingTimer", 
    "_TimersPanel__updatePanelPosition", 
    "_TimersPanel__updateRepairingTimer", 
    "_TimersPanel__updateSmokeTimer", 
    "_dispose", 
    "_generateMainTimersData", 
    "_generateSecondaryTimersData", 
    "_getInspireSecondaryTimerText", 
    "_getNotificationTimerData", 
    "_getTimersCollectionCls", 
    "_hideTimer", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_showDeathZoneTimer", 
    "_showDestroyTimer", 
    "_showTimer", 
    "_updateInspireTimer", 
    "lobbyContext", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__hasOverlappingMechanic

- Kind: method
- Signature: (self, vTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__hideAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__initData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrlMode", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onCrosshairViewChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onVehicleControlling

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__playDeathZoneSound

- Kind: method
- Signature: (self, code, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__playStunSoundIfNeed

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setFireInVehicle

- Kind: method
- Signature: (self, isInFire)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInFire"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setVehicleInMapDeathZone

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setVehicleInWaringZone

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showCaptureBlockTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showStunTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showTargetDesignatorSpottedWarningTimer

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__stopSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateDangerZoneWarningNotification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateHealingTimer

- Kind: method
- Signature: (self, isSourceVehicle, isInactivation, endTime, duration, senderKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isSourceVehicle", 
      "isInactivation", 
      "endTime", 
      "duration", 
      "senderKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updatePanelPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateRepairingTimer

- Kind: method
- Signature: (self, isSourceVehicle, isInactivation, endTime, duration, senderKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isSourceVehicle", 
      "isInactivation", 
      "endTime", 
      "duration", 
      "senderKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateSmokeTimer

- Kind: method
- Signature: (self, smokeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smokeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._generateMainTimersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._generateSecondaryTimersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getInspireSecondaryTimerText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSourceVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getNotificationTimerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 13, 
    "argument_names": [
      "self", 
      "typeId", 
      "iconName", 
      "linkage", 
      "color", 
      "noiseVisible", 
      "pulseVisible", 
      "text", 
      "countdownVisible", 
      "isCanBeMainType", 
      "priority", 
      "iconOffsetY", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "orange", 
      "False", 
      "False", 
      "", 
      "True", 
      "False", 
      "10000", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getTimersCollectionCls

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._hideTimer

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showDeathZoneTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showDestroyTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "typeID", 
      "totalTime", 
      "level", 
      "finishTime", 
      "startTime", 
      "isRestored"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._updateInspireTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "isSourceVehicle", 
      "isInactivation", 
      "endTime", 
      "duration", 
      "primary", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "as_hideS", 
    "as_hideSecondaryTimerS", 
    "as_setInitDataS", 
    "as_setSecondaryTimeSnapshotS", 
    "as_setSecondaryTimerTextS", 
    "as_setSpeedS", 
    "as_setTimeInSecondsS", 
    "as_setTimeSnapshotS", 
    "as_setTimerTextS", 
    "as_setVerticalOffsetS", 
    "as_showS", 
    "as_showSecondaryTimerS", 
    "as_turnOnStackViewS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_hideS

- Kind: method
- Signature: (self, timerTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timerTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_hideSecondaryTimerS

- Kind: method
- Signature: (self, secTimerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "secTimerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSecondaryTimeSnapshotS

- Kind: method
- Signature: (self, secTimerID, totalSeconds, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "secTimerID", 
      "totalSeconds", 
      "currentTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSecondaryTimerTextS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "secTimerID", 
      "title", 
      "description"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSpeedS

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimeInSecondsS

- Kind: method
- Signature: (self, timerTypeID, totalSeconds, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerTypeID", 
      "totalSeconds", 
      "currentTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimeSnapshotS

- Kind: method
- Signature: (self, timerTypeID, totalSeconds, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerTypeID", 
      "totalSeconds", 
      "timeLeft"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimerTextS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerID", 
      "title", 
      "description"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setVerticalOffsetS

- Kind: method
- Signature: (self, offsetY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offsetY"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_showS

- Kind: method
- Signature: (self, timerTypeID, timerViewTypeID, isBubble)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerTypeID", 
      "timerViewTypeID", 
      "isBubble"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_showSecondaryTimerS

- Kind: method
- Signature: (self, secTimerID, totalSeconds, currentTime, secondInRow, isRestored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "secTimerID", 
      "totalSeconds", 
      "currentTime", 
      "secondInRow", 
      "isRestored"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_turnOnStackViewS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.VehicleMechanicKeys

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_hideView", 
    "_isRestored", 
    "_showView", 
    "_startTick", 
    "_stopTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._hideView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._showView

- Kind: method
- Signature: (self, isBubble)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBubble"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_clazz", 
    "_panel", 
    "_timers", 
    "addSecondaryTimer", 
    "addTimer", 
    "clear", 
    "removeSecondaryTimer", 
    "removeTimer", 
    "removeTimers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.addSecondaryTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "typeID", 
      "viewID", 
      "totalTime", 
      "finishTime", 
      "startTime", 
      "isRestored"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.addTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "typeID", 
      "viewID", 
      "totalTime", 
      "finishTime", 
      "startTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeSecondaryTimer

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeTimer

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeTimers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._MAX_DISPLAYED_SECONDARY_STATUS_TIMERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_hideView", 
    "_isRestored", 
    "_setViewSnapshot", 
    "_showView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._hideView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._showView

- Kind: method
- Signature: (self, isBubble)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBubble"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PythonTimerMixin__onReplayPaused", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin._PythonTimerMixin__onReplayPaused

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularStackTimersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin", 
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularTimersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin", 
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayStackTimersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin", 
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayTimersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin", 
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_StackTimersCollection__evaluateMultipleStatusStates", 
    "_StackTimersCollection__findNextPriorityByPriorityMap", 
    "_StackTimersCollection__setNextPriorityTimer", 
    "_TIMERS_PRIORITY", 
    "_currentSecondaryTimers", 
    "_currentTimer", 
    "_maxDisplayedSecondaryTimers", 
    "_priorityMap", 
    "_prioritySecondaryMap", 
    "addSecondaryTimer", 
    "addTimer", 
    "clear", 
    "getActiveSecondaryTimerIDs", 
    "getTimer", 
    "hasActiveSecondaryTimer", 
    "removeSecondaryTimer", 
    "removeTimer", 
    "removeTimers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__evaluateMultipleStatusStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bubble"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__findNextPriorityByPriorityMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__setNextPriorityTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldTimer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.addSecondaryTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "typeID", 
      "viewID", 
      "totalTime", 
      "finishTime", 
      "startTime", 
      "isRestored"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.addTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "typeID", 
      "viewID", 
      "totalTime", 
      "finishTime", 
      "startTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.getActiveSecondaryTimerIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timerID", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.hasActiveSecondaryTimer

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeSecondaryTimer

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeTimer

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeTimers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TIMER_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "BERSERKER", 
    "CAPTURE_BLOCK", 
    "COMP7_AGGRESSIVE_DETECTION", 
    "COMP7_ALLY_SUPPORT", 
    "COMP7_AOE_HEAL", 
    "COMP7_AOE_INSPIRE", 
    "COMP7_ARTYLLERY_SUPPORT", 
    "COMP7_BERSERK", 
    "COMP7_CONCENTRATION", 
    "COMP7_FAST_RECHARGE", 
    "COMP7_HUNTER", 
    "COMP7_ILLUMINATION_FLARE", 
    "COMP7_JUGGERNAUT", 
    "COMP7_MARCH", 
    "COMP7_POINT_RECON", 
    "COMP7_RISKY_ATTACK", 
    "COMP7_RISKY_ATTACK_HEAL", 
    "COMP7_SNIPER", 
    "COMP7_SURE_SHOT", 
    "CORRODING_SHOT", 
    "CRITICAL_VIEW", 
    "DAMAGING_SMOKE", 
    "DAMAGING_ZONE", 
    "DANGER_ZONE", 
    "DEATH_ZONE", 
    "DROWN", 
    "EVENT_WARNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "GAS_ATTACK", 
    "HALF_OVERTURNED", 
    "HEALING", 
    "HEALING_CD", 
    "HP_RESTORE_ON_DAMAGE", 
    "INSPIRE", 
    "INSPIRE_CD", 
    "INSPIRE_INACTIVATION_SOURCE", 
    "INSPIRE_SOURCE", 
    "LOOT_PICKUP", 
    "MAP_DEATH_ZONE", 
    "ORANGE_ZONE", 
    "OVERTURNED", 
    "POI_BLOCKED_NOT_INVADER", 
    "POI_BLOCKED_NOT_USED_ABILITY", 
    "POI_BLOCKED_OVERTURNED", 
    "POI_CAPTURING", 
    "POI_CAPTURING_INTERRUPTED", 
    "POI_COOLDOWN", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIRING_CD", 
    "RESUPPLY", 
    "SECTOR_AIRSTRIKE", 
    "SHOT_PASSION", 
    "SMOKE", 
    "STEALTH_RADAR", 
    "STEALTH_RADAR_INACTIVE", 
    "STUN", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE", 
    "UNDER_FIRE", 
    "WARNING_VIEW", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addTimer", 
    "clear", 
    "removeTimer", 
    "removeTimers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.addTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "typeID", 
      "viewID", 
      "totalTime", 
      "finishTime", 
      "startTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.removeTimer

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.removeTimers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._VERTICAL_SHIFT_WITH_AUTOLOADER_IN_SNIPER_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._hideTimerView

- Kind: function
- Signature: (typeID, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typeID", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._logger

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel._showTimerView

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "typeID", 
      "viewID", 
      "view", 
      "totalTime", 
      "isBubble", 
      "currentTime", 
      "secondInRow", 
      "isRestored"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.almostEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "a", 
      "b", 
      "epsilon"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0004"
    ], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.hasVehicleDescrMechanic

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.isAutoReloadGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.viewitems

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.viewvalues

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

- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.BATTLE_NOTIFICATIONS_TIMER_COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.BATTLE_NOTIFICATIONS_TIMER_LINKAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.delay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.isSkipable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.processDelayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.skip (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.finishTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.totalTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.typeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.viewID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_hideSecondaryTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSecondaryTimeSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSecondaryTimerTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimeInSecondsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimeSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimerTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setVerticalOffsetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_showSecondaryTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_turnOnStackViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__hasOverlappingMechanic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__hideAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__initData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__playDeathZoneSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__playStunSoundIfNeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setFireInVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setVehicleInMapDeathZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setVehicleInWaringZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showCaptureBlockTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showStunTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showTargetDesignatorSpottedWarningTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__stopSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateDangerZoneWarningNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateHealingTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updatePanelPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateRepairingTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateSmokeTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._generateMainTimersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._generateSecondaryTimersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getInspireSecondaryTimerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getNotificationTimerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getTimersCollectionCls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._hideTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showDeathZoneTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showDestroyTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._updateInspireTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — INHERITS → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.addSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.addTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeTimers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin._PythonTimerMixin__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularStackTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularStackTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayStackTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayStackTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__evaluateMultipleStatusStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__findNextPriorityByPriorityMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__setNextPriorityTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.addSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.addTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.getActiveSecondaryTimerIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.getTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.hasActiveSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeTimers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TIMER_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.addTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.removeTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.removeTimers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:33Z | runtime_introspection | Read-only REPL inventory: 299 symbols and 306 relationships.
