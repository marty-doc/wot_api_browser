# gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:32Z
- Symbols: 297
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AvatarInputHandler", 
    "BATTLE_NOTIFICATIONS_TIMER_TYPES", 
    "BigWorld", 
    "BuffSN", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "DamagingSmokeSN", 
    "DeathZoneDamagingSN", 
    "DeathZoneDangerSN", 
    "DeathZoneWarningSN", 
    "DestroyMiscTimerSN", 
    "DrownSN", 
    "EnemySmokeSN", 
    "FireSN", 
    "HalfOverturnedSN", 
    "HealingCooldownSN", 
    "HealingSN", 
    "IBattleSessionProvider", 
    "InspireCooldownSN", 
    "InspireInactivationSourceSN", 
    "InspireSN", 
    "InspireSourceSN", 
    "LocalizationProvider", 
    "OverturnedSN", 
    "PersonalDeathZoneSN", 
    "R", 
    "RepairingCooldownSN", 
    "RepairingSN", 
    "SimpleSnapshotHandler", 
    "SmokeSN", 
    "StaticDeathZoneSN", 
    "StatusNotificationItem", 
    "StunSN", 
    "TIMER_VIEW_STATE", 
    "TimeSnapshotHandler", 
    "TimerSN", 
    "UnderFireSN", 
    "VEHICLE_MISC_STATUS", 
    "VEHICLE_VIEW_STATE", 
    "VehicleStateSN", 
    "_BaseHealingSN", 
    "_BaseRepairingSN", 
    "_DeathZoneSN", 
    "_DestroyTimerSN", 
    "_InspireBaseSN", 
    "_OverturnedBaseSN", 
    "_SmokeBase", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Kind: method
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__checkSections

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__constructComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._readCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.activatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrlModeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.deactivatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.enableDynamicCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.enableHullLock

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getAutorotation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getKillerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getMarkerPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getTargeting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleAxisEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isATSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isControlModeChangeAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isDualGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isFlashBangAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isGuiVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isHullLockEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isMagneticAimEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isObserverFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isSniperStabilized

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isToControlModeSwitchEnabled

- Kind: method
- Signature: (cls, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.movingToRespawnBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.notifyCameraChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onControlModeChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onExplosionImpulse

- Kind: method
- Signature: (self, position, impulseValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onObserverControlModeChanged

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onProjectileHit

- Kind: method
- Signature: (self, position, caliber, sensitivity, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onSpecificImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleCollision

- Kind: method
- Signature: (self, vehicle, impactVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleDeath

- Kind: method
- Signature: (self, vehicle, exploded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleShaken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.reloadDynamicSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.remoteCameraSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.selectPlayer

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setKillerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.showClientGunMarkers

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.showServerGunMarker

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.switchAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateClientGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateDualAccGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateServerGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BATTLE_NOTIFICATIONS_TIMER_TYPES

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInActivationState", 
    "_isValidForUpdateVisibility", 
    "_update", 
    "_updateTimeValues"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._isValidForUpdateVisibility

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._updateTimeValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CTRL_MODE_NAME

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_canBeShown", 
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN._canBeShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_canBeShown", 
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN._canBeShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_canBeShown", 
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN._canBeShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSupportedMiscStatus", 
    "_update", 
    "getItemID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN._getSupportedMiscStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSupportedLevel", 
    "_getSupportedMiscStatus", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN._getSupportedMiscStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_update", 
    "getItemID", 
    "getViewTypeID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInActivationState", 
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInActivationState", 
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInActivationState", 
    "_getTitle", 
    "_shouldProcessInspireSource", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._shouldProcessInspireSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_stringResource"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider._stringResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PersonalDeathZoneSN__hideTimer", 
    "_getDescription", 
    "_update", 
    "destroy", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._PersonalDeathZoneSN__hideTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._getDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setTimeParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler.setTimeParams

- Kind: method
- Signature: (self, totalTime, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "totalTime", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getSupportedLevel", 
    "_update", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._getDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "NOT_CHANGE_DEFAULT_ICON", 
    "_getIsPulseVisible", 
    "_sendUpdate", 
    "_setVisible", 
    "destroy", 
    "getItemID", 
    "getVO", 
    "getViewTypeID", 
    "isVisible", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._getIsPulseVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._sendUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._setVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTitle", 
    "_update", 
    "getItemID", 
    "getViewTypeID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TIMER_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "getCurrentTimeSnapshot", 
    "setTimeParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.getCurrentTimeSnapshot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.setTimeParams

- Kind: method
- Signature: (self, totalTime, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "totalTime", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TimerSN__applySnapshot", 
    "_TimerSN__destroyHandler", 
    "_updateTimeParams", 
    "destroy", 
    "getVO", 
    "setTimeHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._TimerSN__applySnapshot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currTime", 
      "totalTime", 
      "isUpdateRequired"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._TimerSN__destroyHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._updateTimeParams

- Kind: method
- Signature: (self, totalTime, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "totalTime", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.setTimeHandler

- Kind: method
- Signature: (self, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_update", 
    "getItemID", 
    "getViewTypeID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VEHICLE_MISC_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "DESTROYED_DEVICE_IS_REPAIRING", 
    "DUALGUN_CHARGER_STATE", 
    "IN_DEATH_ZONE", 
    "IS_OBSERVED_BY_ENEMY", 
    "OTHER_VEHICLE_DAMAGED_DEVICES_VISIBLE", 
    "SIEGE_MODE_STATE_CHANGED", 
    "VEHICLE_DROWN_WARNING", 
    "VEHICLE_IS_OVERTURNED", 
    "_NOT_USED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HIDE_STATES_TRIGGERS", 
    "_VehicleStateSN__onCameraChanged", 
    "_VehicleStateSN__onEquipmentComponentUpdated", 
    "_VehicleStateSN__onVehicleStateUpdated", 
    "_VehicleStateSN__update", 
    "_getDescription", 
    "_getEquipmentName", 
    "_getTitle", 
    "_onVehicleControlling", 
    "_sessionProvider", 
    "_setIsCameraFixed", 
    "_subscribeOnVehControlling", 
    "_update", 
    "_updateText", 
    "destroy", 
    "isVisible", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationItem"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onEquipmentComponentUpdated

- Kind: method
- Signature: (self, _, vehicleID, equipmentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "vehicleID", 
      "equipmentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getEquipmentName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._setIsCameraFixed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._subscribeOnVehControlling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._updateText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getItemID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getTitle", 
    "getItemID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_canBeShown", 
    "_getDescription", 
    "_update", 
    "getItemID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._canBeShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._getDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ANY_SUPPORTED_LEVEL", 
    "_getSupportedLevel", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTitle", 
    "_isValidForUpdateVisibility", 
    "_shouldProcessInspireSource", 
    "getItemID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._isValidForUpdateVisibility

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._shouldProcessInspireSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDescription", 
    "_getSupportedMiscStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN._getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN._getSupportedMiscStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSmokeData", 
    "_update", 
    "getItemID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase._getSmokeData

- Kind: method
- Signature: (self, smokesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smokesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 463, 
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

- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BATTLE_NOTIFICATIONS_TIMER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._isValidForUpdateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._updateTimeValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN._getSupportedMiscStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN._getSupportedMiscStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._shouldProcessInspireSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider._stringResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._PersonalDeathZoneSN__hideTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler.setTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._getIsPulseVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._sendUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TIMER_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.getCurrentTimeSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.setTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._TimerSN__applySnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._TimerSN__destroyHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._updateTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.setTimeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onEquipmentComponentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getEquipmentName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._setIsCameraFixed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._subscribeOnVehControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._updateText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._isValidForUpdateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._shouldProcessInspireSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN._getSupportedMiscStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase._getSmokeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:32Z | runtime_introspection | Read-only REPL inventory: 297 symbols and 304 relationships.
