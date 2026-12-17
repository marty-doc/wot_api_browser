# cgf_components.cgf_client_module runtime API

- Module: cgf_components.cgf_client_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:26Z
- Symbols: 540
- Resources: 0

## Runtime symbols

### cgf_components.cgf_client_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 145, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AcceleratorStatusTrackerComponent", 
    "AcceleratorStatusTrackerComponentSystem", 
    "AccuracyStacksMechanicSystem", 
    "ArenaCameraSystem", 
    "ArmorInspectorComponent", 
    "ArmorInspectorSystem", 
    "ArtilleryFortColorComponent", 
    "AssemblingStagesComponent", 
    "AttackArtilleryFortColorSystem", 
    "AuditionsSystem", 
    "AvatarAttachedVehicleWatcherComponent", 
    "AvatarAttachedVehicleWatcherSystem", 
    "BigWorld", 
    "BustleFeedVariableStorageCachingSystem", 
    "CGF", 
    "CameraComponents", 
    "CgfStateMachine", 
    "ChangeModelOnColorBlindComponent", 
    "ChangeModelOnColorBlindComponentSystem", 
    "ChangeModelOnDeathComponent", 
    "ClickSystem", 
    "ClickVSEComponentsSystem", 
    "ClientAbilitiesModule", 
    "ClientArmorInspectorModule", 
    "ClientCommonModule", 
    "ClientKillCamModule", 
    "ClientSelectableComponentsSystem", 
    "ClientUiModule", 
    "ClientVehicleAbilitiesModule", 
    "ClientWorld", 
    "ColorComponent", 
    "ColorSystem", 
    "CombatMarker", 
    "CombatMarkerSystem", 
    "CommonTankAppearanceActivateSystem", 
    "CommonTankAppearanceUpdateSystem", 
    "CompoundAppearanceDirtUpdateSystem", 
    "CrashedTracksController", 
    "CrashedTracksSystem", 
    "CrestMovingEffectsComponent", 
    "CrestMovingEffectsSystem", 
    "CustomEffectManager", 
    "CustomEffectManagerSystem", 
    "DeathComponentSystem", 
    "DestructibleEntityStatesSystem", 
    "DetachedTurretSystem", 
    "EffectOnDeathComponent", 
    "EffectOnShotComponent", 
    "GFMarkersCreatorSystem", 
    "GenericComponents", 
    "GpuDecals", 
    "GunAuditionsSystem", 
    "HAS_DEV_RESOURCES", 
    "HangarAppearanceSystem", 
    "HangarCameraModule", 
    "HangarCameraSystem", 
    "HangarOperationsComponent", 
    "HangarOperationsModule", 
    "HangarOperationsSystem", 
    "HangarSelectionModule", 
    "HighlightComponent", 
    "HighlightSystem", 
    "Highlighter", 
    "HighlighterSystem", 
    "HoverGroupSystem", 
    "HoverGroupTrackerComponent", 
    "HoverSoundComponent", 
    "HoverSystem", 
    "HoverableComponent", 
    "HullAimingController", 
    "HullAimingSystem", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "IsHighlighted", 
    "IsHoveredComponent", 
    "KillCamVisualEffectComponentSystem", 
    "LobbyFlashMarker", 
    "LobbyFlashMarkerVisibility", 
    "LobbyMarkersSystem", 
    "LobbyMarkersVisibilitySystem", 
    "LobbyModule", 
    "MapZoneSystem", 
    "NozzleActivationSyncComponent", 
    "NozzleController", 
    "NozzleControllerComponentSystem", 
    "OnPlayerInZoneSystem", 
    "OpenBrowserOnClickComponent", 
    "PersonalMissionsSelectionComponent", 
    "PetModule", 
    "PetPlaceComponent", 
    "PetPrefabSystem", 
    "PostBattleBoardComponent", 
    "PostBattleModule", 
    "PostBattleSystem", 
    "PowerModeActiveProgressLayers", 
    "PowerModeMechanicSystem", 
    "PowerModeRTPCComponent", 
    "RTPCComponentSystem", 
    "RandomEventZoneUINotification", 
    "RechargeableNitroMechanicSystem", 
    "RechargeableNitroRTPCComponent", 
    "RocketAccelerationStateListener", 
    "RocketAccelerationSystem", 
    "RocketAccelerationTerrainEffect", 
    "SERVER_TICK_LENGTH", 
    "SelectionComponent", 
    "SequenceNetworkSyncSystem", 
    "SerialNumberComponent", 
    "SerialNumberComponentSystem", 
    "SerialNumberSwitcher", 
    "ShotColorTransmissionComponent", 
    "ShotReceiverSystem", 
    "ShotsReceiver", 
    "SiegeEffectsController", 
    "SoundOnDeathComponent", 
    "SoundOnShotComponent", 
    "StagedJetBoostersComponentSystem", 
    "StateMachineNetworkSyncSystem", 
    "StatisticDisplayComponent", 
    "TargetDesignatorSoundSystem", 
    "TemperatureGunMechanicSystem", 
    "TrackedStatisticComponentSystem", 
    "TriggerVSEComponent", 
    "TriggerVisualScriptComponentsSystem", 
    "VehicleAppearanceComponent", 
    "VehicleAppearanceModule", 
    "VehicleHealthObserverSystem", 
    "VehicleNitroExhaustEffectComponent", 
    "VehicleNitroExhaustEffectComponentSystem", 
    "VehicleShadowManager", 
    "VehicleShadowSystem", 
    "VehicleStickersSystem", 
    "VehicleToCameraAlignmentComponent", 
    "VehicleToCameraAlignmentModule", 
    "VehicleToCameraAlignmentSystem", 
    "Vehicular", 
    "WeatherZoneUINotification", 
    "ZoneHint", 
    "ZoneMarker", 
    "absolute_import", 
    "bonusCapsPredicate", 
    "cgf_components", 
    "clientWorldsPredicate", 
    "registerModule"
  ]
}

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS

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

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS", 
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

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS", 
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

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS", 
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

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS", 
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

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS", 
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

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "target", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Activated", 
    "BoosterAccess", 
    "Deactivated", 
    "Iterate", 
    "Reactions", 
    "_AcceleratorStatusTrackerComponentSystem__update", 
    "commonUpdate", 
    "onAdded", 
    "onProcess", 
    "onRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem._AcceleratorStatusTrackerComponentSystem__update

- Kind: method
- Signature: (self, tracker, status, flag, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "tracker", 
      "status", 
      "flag", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/accelerator_status_tracker.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/accelerator_status_tracker.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onAdded

- Kind: method
- Signature: (self, go, tracker, boosterAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "go", 
      "tracker", 
      "boosterAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/accelerator_status_tracker.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onProcess

- Kind: method
- Signature: (self, tracker, boosterAccess, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tracker", 
      "boosterAccess", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/accelerator_status_tracker.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onRemoved

- Kind: method
- Signature: (self, tracker, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tracker", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/accelerator_status_tracker.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/accelerator_status_tracker.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AccuracyStacksMechanicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AccuracyActivated", 
    "AccuracyControllerAccess", 
    "AccuracyDeactivated", 
    "AccuracyIterate", 
    "Reactions", 
    "_AccuracyStacksMechanicSystem__getAccuracyStacksProgress", 
    "_AccuracyStacksMechanicSystem__setAccuracyStacksRTPC", 
    "commonUpdate", 
    "onAccuracyStacksRTPCAdded", 
    "onAccuracyStacksRTPCProcess", 
    "onAccuracyStacksRTPCRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__getAccuracyStacksProgress

- Kind: method
- Signature: (cls, controllerGO, accuracyStacksController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "controllerGO", 
      "accuracyStacksController"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__setAccuracyStacksRTPC

- Kind: method
- Signature: (cls, accuracyStacksComponent, accuracyStacksController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "accuracyStacksComponent", 
      "accuracyStacksController"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCAdded

- Kind: method
- Signature: (self, gameObject, accuracyStacksComponent, accuracyControllerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "accuracyStacksComponent", 
      "accuracyControllerAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCProcess

- Kind: method
- Signature: (self, accuracyStacksComponent, accuracyControllerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accuracyStacksComponent", 
      "accuracyControllerAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCRemoved

- Kind: method
- Signature: (self, accuracyStacksComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accuracyStacksComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArenaCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CameraActivated", 
    "CameraDeactivated", 
    "Reactions", 
    "getCameraTransform", 
    "onCameraAdded", 
    "onCameraRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.ArenaCameraSystem.getCameraTransform

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArenaCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent, transformComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraComponent", 
      "transformComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArenaCameraSystem.onCameraRemoved

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArenaCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArenaCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/arena_camera_manager.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ArmorInspectorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "HangarVehicleAccess", 
    "InspectorActivated", 
    "InspectorDeactivated", 
    "Reactions", 
    "_clientColorSettingsChanged", 
    "_registerAttachmentsUpdates", 
    "_retryPending", 
    "_setSettings", 
    "_settingsCore", 
    "_show", 
    "_showImpl", 
    "_unregisterAttachmentsUpdates", 
    "onAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.ArmorInspectorSystem._clientColorSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem._registerAttachmentsUpdates

- Kind: method
- Signature: (self, vehicle, armorInspector, gameObject, tierModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "armorInspector", 
      "gameObject", 
      "tierModel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem._retryPending

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem._setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem._show

- Kind: method
- Signature: (self, vehicle, gameObject, tierModel, showProbability, withFade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "gameObject", 
      "tierModel", 
      "showProbability", 
      "withFade"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem._showImpl

- Kind: method
- Signature: (self, vehicle, gameObject, tierModel, showProbability, withFade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "gameObject", 
      "tierModel", 
      "showProbability", 
      "withFade"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem._unregisterAttachmentsUpdates

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem.onAdded

- Kind: method
- Signature: (self, gameObject, armorInspector, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "armorInspector", 
      "vehicleAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem.onRemoved

- Kind: method
- Signature: (self, gameObject, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArmorInspectorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ArtilleryFortColorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "colorComponent", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.AssemblingStagesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "cape", 
    "category", 
    "domain", 
    "editorTitle", 
    "stage_0", 
    "stage_0_fade", 
    "stage_1", 
    "stage_10", 
    "stage_10_fade", 
    "stage_11", 
    "stage_11_fade", 
    "stage_12", 
    "stage_12_fade", 
    "stage_13", 
    "stage_13_fade", 
    "stage_14", 
    "stage_14_fade", 
    "stage_15", 
    "stage_15_fade", 
    "stage_1_fade", 
    "stage_2", 
    "stage_2_fade", 
    "stage_3", 
    "stage_3_fade", 
    "stage_4", 
    "stage_4_fade", 
    "stage_5", 
    "stage_5_fade", 
    "stage_6", 
    "stage_6_fade", 
    "stage_7", 
    "stage_7_fade", 
    "stage_8", 
    "stage_8_fade", 
    "stage_9", 
    "stage_9_fade", 
    "support"
  ], 
  "bases": [
    "cgf_components.pm30_hangar_components.Stages"
  ]
}

### cgf_components.cgf_client_module.AttackArtilleryFortColorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ColorAccess", 
    "EntitySyncAccess", 
    "FortColorActivated", 
    "FortColorDeactivated", 
    "FortColorIterate", 
    "Reactions", 
    "_AttackArtilleryFortColorSystem__settingsCore", 
    "changeColor", 
    "colorSettingsChanged", 
    "handleColorComponentAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.changeColor

- Kind: method
- Signature: (self, fortColor, entitySyncAccess, colorAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fortColor", 
      "entitySyncAccess", 
      "colorAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.colorSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.handleColorComponentAdded

- Kind: method
- Signature: (self, gameObject, fortColor, entitySyncAccess, colorAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "fortColor", 
      "entitySyncAccess", 
      "colorAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AuditionsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "VehicleAccess", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.AuditionsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AuditionsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/audition_component_2d.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activeFor", 
    "category", 
    "clear", 
    "destroy", 
    "domain", 
    "editorTitle", 
    "subscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.subscribe

- Kind: method
- Signature: (self, event, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Reactions", 
    "VehicleAccess", 
    "WatcherActivated", 
    "WatcherDeactivated", 
    "WatcherRemoved", 
    "_activate", 
    "_deactivate", 
    "_onActivated", 
    "_shouldBeActive", 
    "_updateHierarchy", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._activate

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._deactivate

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._onActivated

- Kind: method
- Signature: (self, go, component, vehAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "go", 
      "component", 
      "vehAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._shouldBeActive

- Kind: method
- Signature: (attachedVehicle, currentVehicle, activeFor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "attachedVehicle", 
      "currentVehicle", 
      "activeFor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._updateHierarchy

- Kind: method
- Signature: (self, go, vehGO, activeFor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "go", 
      "vehGO", 
      "activeFor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/bustle_feed.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "colorBlindModelPath", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ChangeModelAccess", 
    "ChangeModelActivated", 
    "ChangeModelDeactivated", 
    "ModelAccess", 
    "Reactions", 
    "_clientColorSettingsChanged", 
    "_settingsCore", 
    "onAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem._clientColorSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.onAdded

- Kind: method
- Signature: (self, gameObject, component, modelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "component", 
      "modelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.onRemoved

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ChangeModelOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "delay", 
    "domain", 
    "editorTitle", 
    "group", 
    "modelPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ClickSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ClickIterate", 
    "Reactions", 
    "_hangarSpace", 
    "_onMouseDown", 
    "_onMouseUp", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.ClickSystem._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClickSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClickSystem._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClickSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClickSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClickSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClickSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClickSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClickVSEComponentsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ComponentActivated", 
    "ComponentDeactivated", 
    "Reactions", 
    "handleComponentAdded", 
    "handleComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.ClickVSEComponentsSystem.handleComponentAdded

- Kind: method
- Signature: (self, selectionComponent, vseComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClickVSEComponentsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectionComponent", 
      "vseComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClickVSEComponentsSystem.handleComponentRemoved

- Kind: method
- Signature: (self, selectionComponent, vseComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClickVSEComponentsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectionComponent", 
      "vseComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClickVSEComponentsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClickVSEComponentsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClientAbilitiesModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ClientArmorInspectorModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ClientCommonModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ClientKillCamModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ClientSelectableComponentsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BrowserActivated", 
    "BrowserDeactivated", 
    "Reactions", 
    "handleOpenBrowserOnClickAdded", 
    "handleOpenBrowserOnClickRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.ClientSelectableComponentsSystem.handleOpenBrowserOnClickAdded

- Kind: method
- Signature: (self, openBrowserOnClickComponent, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClientSelectableComponentsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "openBrowserOnClickComponent", 
      "selectionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClientSelectableComponentsSystem.handleOpenBrowserOnClickRemoved

- Kind: method
- Signature: (self, openBrowserOnClickComponent, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClientSelectableComponentsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "openBrowserOnClickComponent", 
      "selectionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClientSelectableComponentsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ClientSelectableComponentsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ClientUiModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ClientVehicleAbilitiesModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ClientWorld

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AllWorlds", 
    "BATTLE", 
    "EDITOR", 
    "HANGAR", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### cgf_components.cgf_client_module.ColorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "color", 
    "colorParamName", 
    "domain", 
    "editorTitle", 
    "group", 
    "model"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ColorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ColorActivated", 
    "ColorIterate", 
    "ModelAccess", 
    "Reactions", 
    "handleColorComponentAdded", 
    "processingHandler", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.ColorSystem.handleColorComponentAdded

- Kind: method
- Signature: (self, colorComponent, modelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ColorSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "colorComponent", 
      "modelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ColorSystem.processingHandler

- Kind: method
- Signature: (self, colorComponent, modelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ColorSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "colorComponent", 
      "modelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ColorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ColorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CombatMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "areaRadius", 
    "disappearanceRadius", 
    "distanceFieldColor", 
    "domain", 
    "editorTitle", 
    "group", 
    "offset", 
    "reverseDisappearing", 
    "shape"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.CombatMarkerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_CombatMarkerSystem__guiSessionProvider", 
    "onAddedMarker", 
    "onRemovedMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.CombatMarkerSystem.onAddedMarker

- Kind: method
- Signature: (self, combatMarker, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CombatMarkerSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "combatMarker", 
      "transform"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CombatMarkerSystem.onRemovedMarker

- Kind: method
- Signature: (self, combatMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CombatMarkerSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combatMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CombatMarkerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CombatMarkerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Activate", 
    "Create", 
    "Deactivate", 
    "Reactions", 
    "Remove", 
    "_CommonTankAppearanceActivateSystem__activateAppearance", 
    "_CommonTankAppearanceActivateSystem__deactivateAppearance", 
    "_CommonTankAppearanceActivateSystem__destroyAppearance", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__activateAppearance

- Kind: method
- Signature: (self, reactions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reactions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__deactivateAppearance

- Kind: method
- Signature: (self, reactions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reactions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__destroyAppearance

- Kind: method
- Signature: (self, reactions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reactions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Reactions", 
    "UpdateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Reactions", 
    "UpdateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_CrashedTracksController__applyVisibilityMask", 
    "_CrashedTracksController__getEmptyTrackStates", 
    "_CrashedTracksController__hasCrashedTracks", 
    "_CrashedTracksController__isBrokenButDebris", 
    "_CrashedTracksController__loadModel", 
    "_CrashedTracksController__onModelLoaded", 
    "_CrashedTracksController__reset", 
    "_CrashedTracksController__resetBrokenTracks", 
    "_CrashedTracksController__setCrashedTrack", 
    "_CrashedTracksController__setupTrackAssembler", 
    "_CrashedTracksController__setupTracksHiding", 
    "activate", 
    "addCrashedTrack", 
    "deactivate", 
    "delCrashedTrack", 
    "destroy", 
    "domain", 
    "getPairsCnt", 
    "getTrackStates", 
    "hasDebris", 
    "isLeftTrackBroken", 
    "isRightTrackBroken", 
    "receiveShotImpulse", 
    "setVehicle", 
    "setVisible", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Kind: method
- Signature: (self, pairsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pairsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Kind: method
- Signature: (self, side, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "side", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__loadModel

- Kind: method
- Signature: (self, trackAssembler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "trackAssembler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__onModelLoaded

- Kind: method
- Signature: (self, resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resources"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex", 
      "isBroken", 
      "hitPoint", 
      "isDebris"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex", 
      "hitPoint", 
      "isFlying", 
      "isDebris"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.getPairsCnt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.getTrackStates

- Kind: method
- Signature: (self, isLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.hasDebris

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.isLeftTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.isRightTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "direction", 
      "impulse"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.setVehicle

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksController.setVisible

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibilityMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrashedTracksSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.CrashedTracksSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrestMovingEffectsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateTransition", 
    "soundMoveDown", 
    "soundMoveUp", 
    "soundStopDown", 
    "soundStopUp"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### cgf_components.cgf_client_module.CrestMovingEffectsComponent.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_effects_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrestMovingEffectsComponent.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_effects_component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrestMovingEffectsComponent.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_effects_component.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrestMovingEffectsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EffectsActivated", 
    "EffectsDeactivated", 
    "Reactions", 
    "_CrestMovingEffectsSystem__onStateChanged", 
    "_CrestMovingEffectsSystem__startMoving", 
    "_CrestMovingEffectsSystem__stopActiveSound", 
    "update"
  ], 
  "bases": [
    "CGF.System", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
  ]
}

### cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__onStateChanged

- Kind: method
- Signature: (self, effectsComponent, previousState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectsComponent", 
      "previousState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_manager.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__startMoving

- Kind: method
- Signature: (self, effectsComponent, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectsComponent", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__stopActiveSound

- Kind: method
- Signature: (self, effectsComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectsComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_manager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CrestMovingEffectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_manager.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Kind: method
- Signature: (self, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__getScrollParams

- Kind: method
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "trackScrolldelta", 
      "hasContact", 
      "matKindsUnderTrack", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.disableDefaultSelectors

- Kind: method
- Signature: (self, disableChassis, disableHull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "disableChassis", 
      "disableHull"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.disableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "settingsFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.enableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.getParameter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.onGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.remapNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fromNode", 
      "toNode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.scheduleResetForEffect

- Kind: method
- Signature: (self, varName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "varName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.setWheelsData

- Kind: method
- Signature: (self, typeDescriptor, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "wheelsAnimator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.update

- Kind: method
- Signature: (self, wheelsAnimator, engineState, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "wheelsAnimator", 
      "engineState", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.CustomEffectManager.variables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

### cgf_components.cgf_client_module.CustomEffectManagerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.CustomEffectManagerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManagerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.DeathComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ChangeModelOnDeathComponentActivated", 
    "ChangeModelOnDeathComponentDeactivated", 
    "EffectOnDeathComponentActivated", 
    "Reactions", 
    "RemoveOnDeathActivated", 
    "SoundOnDeathComponentActivated", 
    "SpawnOnDeathActivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.DeathComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.DeathComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DeathComponent.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.DestructibleEntityStatesSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.DestructibleEntityStatesSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.DestructibleEntityStatesSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.DetachedTurretSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DetachedTurretActivate", 
    "DetachedTurretIterate", 
    "Reactions", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.DetachedTurretSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.DetachedTurretSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.DetachedTurretSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.DetachedTurretSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.EffectOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachToGO", 
    "delay", 
    "domain", 
    "editorTitle", 
    "effectPath", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.EffectOnShotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectPath", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.GFMarkersCreatorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_GFMarkersCreatorSystem__gui", 
    "onMarkerAdded", 
    "onMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.GFMarkersCreatorSystem.onMarkerAdded

- Kind: method
- Signature: (self, markerComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.GFMarkersCreatorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.GFMarkersCreatorSystem.onMarkerRemoved

- Kind: method
- Signature: (self, markerComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.GFMarkersCreatorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.GFMarkersCreatorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.GFMarkersCreatorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.GunAuditionsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GunAuditionActivated", 
    "Reactions", 
    "VehicleAccess", 
    "onGunAuditionAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.GunAuditionsSystem.onGunAuditionAdded

- Kind: method
- Signature: (self, gameObject, gunAudition, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.GunAuditionsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "gunAudition", 
      "vehicleAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/gun_audition_component.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.GunAuditionsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.GunAuditionsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/gun_audition_component.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.cgf_client_module.HangarAppearanceSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "_HangarAppearanceSystem__activateAppearance", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.HangarAppearanceSystem._HangarAppearanceSystem__activateAppearance

- Kind: method
- Signature: (self, reactions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarAppearanceSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reactions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance_system.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarAppearanceSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarAppearanceSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance_system.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HangarCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shiftComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "prevCameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevMatrix", 
      "targetMatrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enableRotation", 
      "enableZoom"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "targetPos", 
      "yaw", 
      "pitch", 
      "distance", 
      "duration", 
      "distConstraints"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "duration", 
      "resetRotation", 
      "resetDistance"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "dofParams"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "instantly", 
      "resetTransform"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "getOperationObject", 
    "operation10", 
    "operation11", 
    "operation8", 
    "operation9"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HangarOperationsComponent.getOperationObject

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HangarOperationsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "HangarOperationActivated", 
    "HangarOperationDeactivated", 
    "HangarOperationIterate", 
    "MissionSelectionActivated", 
    "MissionSelectionDeactivated", 
    "Reactions", 
    "StagesAccess", 
    "addTimer", 
    "getStagesForOperation", 
    "getVehicleForOperation", 
    "onHangarOperationAdded", 
    "onHangarOperationRemoved", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onVehicleClickAction", 
    "setStagesForOperation", 
    "setVehicleGOForOperation", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.HangarOperationsSystem.addTimer

- Kind: method
- Signature: (self, timerName, duration, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerName", 
      "duration", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.getStagesForOperation

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.getVehicleForOperation

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.onHangarOperationAdded

- Kind: method
- Signature: (self, hangarOperationsComponent, stagesAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hangarOperationsComponent", 
      "stagesAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.onHangarOperationRemoved

- Kind: method
- Signature: (self, stagesAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stagesAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.onSelectionAdded

- Kind: method
- Signature: (self, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.onSelectionRemoved

- Kind: method
- Signature: (self, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.onVehicleClickAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.setStagesForOperation

- Kind: method
- Signature: (self, stagesAccess, operationID, vehicleGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "stagesAccess", 
      "operationID", 
      "vehicleGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.setVehicleGOForOperation

- Kind: method
- Signature: (self, operationID, vehicleGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "operationID", 
      "vehicleGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarOperationsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pm30_hangar_components.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HangarSelectionModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "color", 
    "colorIndex", 
    "domain", 
    "drawerMode", 
    "editorTitle", 
    "group", 
    "groupName", 
    "overridenHighlightModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HighlightSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DynamicModelAccess", 
    "DynamicModelHighlightActivated", 
    "DynamicModelHighlightDeactivated", 
    "HighlightComponentDeactivated", 
    "HighlightModelIterate", 
    "HoverActivated", 
    "HoverDeactivated", 
    "Reactions", 
    "_HighlightSystem__edgeDetectDynamicModel", 
    "_HighlightSystem__enableGroupDraw", 
    "onDynamicModelHighlightAdded", 
    "onDynamicModelHighlightRemoved", 
    "onHighlightComponentRemoved", 
    "onHoverAdded", 
    "onHoverRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.HighlightSystem._HighlightSystem__edgeDetectDynamicModel

- Kind: method
- Signature: (self, enable, highlightComponent, dynamicModelComponent, dynamicModelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlightSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "enable", 
      "highlightComponent", 
      "dynamicModelComponent", 
      "dynamicModelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HighlightSystem._HighlightSystem__enableGroupDraw

- Kind: method
- Signature: (self, enable, groupName, highlightModelIterate, dynamicModelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlightSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "enable", 
      "groupName", 
      "highlightModelIterate", 
      "dynamicModelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HighlightSystem.onDynamicModelHighlightAdded

- Kind: method
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess, highlightModelIterate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlightSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "highlightComponent", 
      "dynamicModelComponent", 
      "dynamicModelAccess", 
      "highlightModelIterate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HighlightSystem.onDynamicModelHighlightRemoved

- Kind: method
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess, highlightModelIterate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlightSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "highlightComponent", 
      "dynamicModelComponent", 
      "dynamicModelAccess", 
      "highlightModelIterate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HighlightSystem.onHighlightComponentRemoved

- Kind: method
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlightSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "highlightComponent", 
      "dynamicModelComponent", 
      "dynamicModelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HighlightSystem.onHoverAdded

- Kind: method
- Signature: (self, selection, gameObject, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlightSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "selection", 
      "gameObject", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HighlightSystem.onHoverRemoved

- Kind: method
- Signature: (self, selection, gameObject, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlightSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "selection", 
      "gameObject", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HighlightSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlightSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "HIGHLIGHT_DISABLED", 
    "HIGHLIGHT_OFF", 
    "HIGHLIGHT_ON", 
    "HIGHLIGHT_SIMPLE", 
    "HIGHLIGHT_SUSPENDED", 
    "_Highlighter__doHighlightOperation", 
    "_Highlighter__getVehicle", 
    "_Highlighter__removeHighlightComponent", 
    "_Highlighter__updateHighlightComponent", 
    "activate", 
    "deactivate", 
    "destroy", 
    "domain", 
    "highlight", 
    "isDisabled", 
    "isOn", 
    "isSimpleEdge", 
    "removeHighlight", 
    "resumeHighlight", 
    "sessionProvider", 
    "setVehicle", 
    "setVehicleOwnership", 
    "status", 
    "suspendHighlight", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.Highlighter._Highlighter__doHighlightOperation

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "status", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter._Highlighter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter._Highlighter__removeHighlightComponent

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter._Highlighter__updateHighlightComponent

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "status", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.activate

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.highlight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enable", 
      "forceSimpleEdge", 
      "afterSuspend"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.Highlighter"
}

### cgf_components.cgf_client_module.Highlighter.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.Highlighter"
}

### cgf_components.cgf_client_module.Highlighter.isSimpleEdge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.Highlighter"
}

### cgf_components.cgf_client_module.Highlighter.removeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.resumeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.setVehicleOwnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.Highlighter.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.Highlighter"
}

### cgf_components.cgf_client_module.Highlighter.suspendHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HighlighterSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.HighlighterSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HighlighterSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverGroupSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HoverGroupTrackerAccess", 
    "HoverSoundActivated", 
    "HoverSoundDeactivated", 
    "HoverableActivated", 
    "HoverableDeactivated", 
    "Reactions", 
    "onHoverAdded", 
    "onHoverRemoved", 
    "onHoverSoundAdded", 
    "onHoverSoundRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.HoverGroupSystem.onHoverAdded

- Kind: method
- Signature: (self, hoverableComponent, gameObject, hoverGroupTrackerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hoverableComponent", 
      "gameObject", 
      "hoverGroupTrackerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverGroupSystem.onHoverRemoved

- Kind: method
- Signature: (self, hoverableComponent, gameObject, hoverGroupTrackerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hoverableComponent", 
      "gameObject", 
      "hoverGroupTrackerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverGroupSystem.onHoverSoundAdded

- Kind: method
- Signature: (self, hoverSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoverSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverGroupSystem.onHoverSoundRemoved

- Kind: method
- Signature: (self, hoverSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoverSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverGroupSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverGroupTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addHoveredGO", 
    "domain", 
    "editorTitle", 
    "group", 
    "removeHoveredGO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HoverGroupTrackerComponent.addHoveredGO

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupTrackerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverGroupTrackerComponent.removeHoveredGO

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupTrackerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverSoundComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "hoverAddingSound", 
    "hoverRemovingSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HoverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CameraCollideAccess", 
    "HoverAccess", 
    "HoverIterate", 
    "HoveredActivated", 
    "HoveredDeactivated", 
    "Reactions", 
    "SelectionAccess", 
    "SelectionDeactivated", 
    "_HoverSystem__getGameObjectUnderCursor", 
    "_MAX_PICK_RAY_LEN", 
    "_hangarSpace", 
    "onIsHoveredAdded", 
    "onIsHoveredRemoved", 
    "onIsSelectableRemoved", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.HoverSystem._HoverSystem__getGameObjectUnderCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverSystem.onIsHoveredAdded

- Kind: method
- Signature: (self, vseComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vseComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverSystem.onIsHoveredRemoved

- Kind: method
- Signature: (self, vseComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vseComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverSystem.onIsSelectableRemoved

- Kind: method
- Signature: (self, gameObject, hoverAccess, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "hoverAccess", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverSystem.tick

- Kind: method
- Signature: (self, queue, hoverAccess, hoverStateChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queue", 
      "hoverAccess", 
      "hoverStateChanged"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HoverableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "groupTracker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HullAimingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "deactivate", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "setData", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.HullAimingController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HullAimingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HullAimingController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HullAimingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HullAimingController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HullAimingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HullAimingController.setData

- Kind: method
- Signature: (self, vehicleFilter, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HullAimingController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleFilter", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HullAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AimingDeactivated", 
    "Reactions", 
    "_HullAimingSystem__deactivateAiming", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.HullAimingSystem._HullAimingSystem__deactivateAiming

- Kind: method
- Signature: (self, aimingComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HullAimingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aimingComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.HullAimingSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.HullAimingSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.cgf_client_module.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.cgf_client_module.IsHighlighted

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.IsHoveredComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HighlightActivated", 
    "HighlightDeactivated", 
    "ImpactZoneActivated", 
    "ModelAccess", 
    "Reactions", 
    "_KillCamVisualEffectComponentSystem__settingsCore", 
    "_KillCamVisualEffectComponentSystem__triggerReaction", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem._KillCamVisualEffectComponentSystem__triggerReaction

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/visual_effect_component_manager.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/visual_effect_component_manager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyFlashMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "icon", 
    "textKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.LobbyFlashMarkerVisibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "heroTankMarkerGO", 
    "mainTankMarkerGO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.LobbyMarkersSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EntitySyncAccess", 
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_LobbyMarkersSystem__appLoader", 
    "_LobbyMarkersSystem__getMarkerView", 
    "_LobbyMarkersSystem__getRootEntity", 
    "handleMarkerAdded", 
    "handleMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.LobbyMarkersSystem._LobbyMarkersSystem__getMarkerView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersSystem._LobbyMarkersSystem__getRootEntity

- Kind: method
- Signature: (self, gameObject, entitySyncAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "entitySyncAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersSystem.handleMarkerAdded

- Kind: method
- Signature: (self, gameObject, flashMarkerComponent, transformComponent, entitySyncAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "flashMarkerComponent", 
      "transformComponent", 
      "entitySyncAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersSystem.handleMarkerRemoved

- Kind: method
- Signature: (self, gameObject, entitySyncAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "entitySyncAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Reactions", 
    "VisibilityAccess", 
    "VisibilityActivated", 
    "VisibilityDeactivated", 
    "_LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank", 
    "_LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank", 
    "_LobbyMarkersVisibilitySystem__onHeroTankAction", 
    "handleVisibilityAdded", 
    "handleVisibilityRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank

- Kind: method
- Signature: (component, gameObjectManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "gameObjectManager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank

- Kind: method
- Signature: (component, gameObjectManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "gameObjectManager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__onHeroTankAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "visibilityComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.handleVisibilityAdded

- Kind: method
- Signature: (self, gameObject, lobbyFlashMarkerVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "lobbyFlashMarkerVisibility"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.handleVisibilityRemoved

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/marker_component.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.LobbyModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.MapZoneSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "AreaTriggerAccess", 
    "MinimapChangerAccess", 
    "MinimapChangerActivated", 
    "MinimapChangerDeactivated", 
    "RandomEventUIAndTimerActivated", 
    "RandomEventUINotificationsAccess", 
    "RandomEventUINotificationsActivated", 
    "RandomEventUINotificationsDeactivated", 
    "RandomEventUINotificationsIterate", 
    "Reactions", 
    "VehicleAccess", 
    "WeatherUINotificationsAccess", 
    "WeatherUINotificationsActivated", 
    "WeatherUINotificationsDeactivated", 
    "WeatherUINotificationsIterate", 
    "ZoneHintsAccess", 
    "ZoneHintsActivated", 
    "ZoneHintsDeactivated", 
    "ZoneHintsIterate", 
    "ZoneMarkerAccess", 
    "ZoneMarkerActivated", 
    "ZoneMarkerAndTimerActivated", 
    "ZoneMarkerDeactivated", 
    "ZoneMarkerIterate", 
    "_MapZoneSystem__guiSessionProvider", 
    "_MapZoneSystem__onAvatarReady", 
    "_MapZoneSystem__onEnterRandomEventZone", 
    "_MapZoneSystem__onEnterWeatherZone", 
    "_MapZoneSystem__onEnterZone", 
    "_MapZoneSystem__onEnterZoneHint", 
    "_MapZoneSystem__onExitRandomEventZone", 
    "_MapZoneSystem__onExitWeatherZone", 
    "_MapZoneSystem__onExitZone", 
    "_MapZoneSystem__onExitZoneHint", 
    "_MapZoneSystem__onVehicleChanged", 
    "_MapZoneSystem__onVehicleLeaveWorld", 
    "_MapZoneSystem__subscribeTrigger", 
    "_MapZoneSystem__subscribeVehicleChanges", 
    "_MapZoneSystem__unsubscribeTrigger", 
    "_MapZoneSystem__unsubscribeVehicleChanges", 
    "commonUpdate", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterRandomEventZone

- Kind: method
- Signature: (self, zoneNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneNotification"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterWeatherZone

- Kind: method
- Signature: (self, zoneNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneNotification"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterZone

- Kind: method
- Signature: (self, go, enterCallback, zoneAccessType, who, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "go", 
      "enterCallback", 
      "zoneAccessType", 
      "who", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterZoneHint

- Kind: method
- Signature: (self, zoneHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneHint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitRandomEventZone

- Kind: method
- Signature: (self, zoneNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneNotification"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitWeatherZone

- Kind: method
- Signature: (self, zoneNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneNotification"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitZone

- Kind: method
- Signature: (self, go, exitCallback, zoneAccessType, who, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "go", 
      "exitCallback", 
      "zoneAccessType", 
      "who", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitZoneHint

- Kind: method
- Signature: (self, zoneHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneHint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onVehicleChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__subscribeTrigger

- Kind: method
- Signature: (self, go, zone, zoneAccessType, triggerAccess, enterCallback, exitCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "go", 
      "zone", 
      "zoneAccessType", 
      "triggerAccess", 
      "enterCallback", 
      "exitCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__subscribeVehicleChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__unsubscribeTrigger

- Kind: method
- Signature: (self, zone, triggerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zone", 
      "triggerAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__unsubscribeVehicleChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.MapZoneSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.NozzleActivationSyncComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "endOffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.NozzleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activeStateGameObject", 
    "boosterType", 
    "category", 
    "domain", 
    "editorTitle", 
    "endStateGameObject", 
    "failedStateGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.NozzleControllerComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Activated", 
    "BoosterAccess", 
    "Deactivated", 
    "NozzleActivated", 
    "NozzleControllerAccess", 
    "NozzleDeactivated", 
    "Reactions", 
    "onAddedNozzle", 
    "onAddedSync", 
    "onRemovedNozzle", 
    "onRemovedSync", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.onAddedNozzle

- Kind: method
- Signature: (self, go, nozzle, queue, boosterAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "go", 
      "nozzle", 
      "queue", 
      "boosterAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.onAddedSync

- Kind: method
- Signature: (self, go, sync, activator, boosterAccess, nozzleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "go", 
      "sync", 
      "activator", 
      "boosterAccess", 
      "nozzleAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.onRemovedNozzle

- Kind: method
- Signature: (self, nozzle, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nozzle", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.onRemovedSync

- Kind: method
- Signature: (self, sync, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sync", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "PlayerZoneAccess", 
    "PlayerZoneActivated", 
    "PlayerZoneDeactivated", 
    "Reactions", 
    "VehicleAccess", 
    "_OnPlayerInZoneSystem__onAvatarReady", 
    "_OnPlayerInZoneSystem__onAvatarVehicleChanged", 
    "_OnPlayerInZoneSystem__onEnterReaction", 
    "_OnPlayerInZoneSystem__onExitReaction", 
    "_OnPlayerInZoneSystem__onPrefabLoaded", 
    "_OnPlayerInZoneSystem__onVehicleLeaveWorld", 
    "_OnPlayerInZoneSystem__removeActivePrefab", 
    "_OnPlayerInZoneSystem__updatePlayerPrefab", 
    "onAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onEnterReaction

- Kind: method
- Signature: (self, who, where)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "who", 
      "where"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onExitReaction

- Kind: method
- Signature: (self, who, where)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "who", 
      "where"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onPrefabLoaded

- Kind: method
- Signature: (self, vehicleId, prefabPath, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "prefabPath", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__removeActivePrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__updatePlayerPrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.onAdded

- Kind: method
- Signature: (self, component, trigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "trigger"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.onRemoved

- Kind: method
- Signature: (self, component, trigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "trigger"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_player_in_zone_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.OpenBrowserOnClickComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OpenBrowserOnClickComponent__openBrowser", 
    "doAction", 
    "domain", 
    "editorTitle", 
    "urlProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.OpenBrowserOnClickComponent._OpenBrowserOnClickComponent__openBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OpenBrowserOnClickComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.cgf_client_module.OpenBrowserOnClickComponent.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.OpenBrowserOnClickComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/on_click_components.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PersonalMissionsSelectionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.PetModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.PetPlaceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "names", 
    "placeName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.PetPrefabSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "PlaceIterate", 
    "PlacementActivated", 
    "Reactions", 
    "_PetPrefabSystem__onServerSettingsChanged", 
    "_activePet", 
    "_createPet", 
    "_loadingPet", 
    "_onPrefabLoaded", 
    "_removePet", 
    "_setRTPC", 
    "lobbyContext", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onUpdatePetPlace", 
    "petController", 
    "update", 
    "updateActivePet"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.PetPrefabSystem._PetPrefabSystem__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem._createPet

- Kind: method
- Signature: (self, prefabPath, placeGO, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prefabPath", 
      "placeGO", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem._onPrefabLoaded

- Kind: method
- Signature: (self, loadingPet, petID, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "loadingPet", 
      "petID", 
      "objects", 
      "queue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem._removePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem._setRTPC

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem.onUpdatePetPlace

- Kind: method
- Signature: (self, petPlaceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petPlaceName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PetPrefabSystem.updateActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PostBattleBoardComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.PostBattleModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.PostBattleSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PostBattleActivated", 
    "PostBattleIterate", 
    "Reactions", 
    "applyArenaImage", 
    "onAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.PostBattleSystem.applyArenaImage

- Kind: method
- Signature: (self, mapImageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PostBattleSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapImageName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pbs_components.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PostBattleSystem.onAdded

- Kind: method
- Signature: (self, dynamicComp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PostBattleSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dynamicComp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pbs_components.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PostBattleSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PostBattleSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pbs_components.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PowerModeActiveProgressLayers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "layerNamePattern", 
    "points", 
    "transitionTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.PowerModeMechanicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PowerModeControllerAccess", 
    "PowerModeProgressActivated", 
    "PowerModeProgressDectivated", 
    "PowerModeProgressIterate", 
    "PowerModeRTPCActivated", 
    "PowerModeRTPCDeactivated", 
    "PowerModeRTPCIterate", 
    "Reactions", 
    "VehicleAuditionAccess", 
    "_PowerModeMechanicSystem__getPowerModeActiveProgress", 
    "_PowerModeMechanicSystem__requestActiveProgressLayer", 
    "_PowerModeMechanicSystem__setEnginePowerMode", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__getPowerModeActiveProgress

- Kind: method
- Signature: (cls, powerModeControllerGO, powerModeAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "powerModeControllerGO", 
      "powerModeAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__requestActiveProgressLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "powerModeLayers", 
      "powerModeAccess", 
      "sequence", 
      "isInstantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__setEnginePowerMode

- Kind: method
- Signature: (cls, powerModeRTPCComponent, powerModeAccess, auditionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "powerModeRTPCComponent", 
      "powerModeAccess", 
      "auditionAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PowerModeMechanicSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PowerModeMechanicSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.PowerModeRTPCComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.RTPCComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "RTCPActivated", 
    "RTCPDeactivated", 
    "RTCPIterate", 
    "Reactions", 
    "VehicleAccess", 
    "_RTPCComponentSystem__sessionProvider", 
    "getVehicleComponentForRTPC", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.RTPCComponentSystem.getVehicleComponentForRTPC

- Kind: method
- Signature: (self, rtpcGameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RTPCComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rtpcGameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rtpc_component_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RTPCComponentSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RTPCComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rtpc_component_manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RTPCComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RTPCComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rtpc_component_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RandomEventZoneUINotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "isActive", 
    "trigger", 
    "zoneType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.RandomEventZoneUINotification.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RandomEventZoneUINotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NitroActivated", 
    "NitroControllerAccess", 
    "NitroDeactivated", 
    "NitroIterate", 
    "Reactions", 
    "_RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress", 
    "_RechargeableNitroMechanicSystem__setRechargeableNitroRTPC", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress

- Kind: method
- Signature: (self, rechargeableNitroControllerGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RechargeableNitroMechanicSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rechargeableNitroControllerGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rechargeable_nitro_components.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__setRechargeableNitroRTPC

- Kind: method
- Signature: (self, rechargeableNitroRTPCComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RechargeableNitroMechanicSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rechargeableNitroRTPCComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rechargeable_nitro_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RechargeableNitroMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rechargeable_nitro_components.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RechargeableNitroMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rechargeable_nitro_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RechargeableNitroRTPCComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.RocketAccelerationStateListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "end", 
    "endDuration", 
    "idle", 
    "soundActiveNPC", 
    "soundActivePC", 
    "soundDisable", 
    "soundEmpty", 
    "soundReady", 
    "soundStopNPC", 
    "soundStopPC", 
    "sound_l", 
    "sound_r", 
    "start", 
    "startDuration", 
    "vseComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.RocketAccelerationSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AccelerationActivated", 
    "AccelerationDeactivated", 
    "Reactions", 
    "RocketAccelerationControllerAccess", 
    "VSEComponentAccess", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.RocketAccelerationSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.RocketAccelerationSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rocket_acceleration_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.RocketAccelerationTerrainEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "ground", 
    "sand", 
    "snow", 
    "stone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### cgf_components.cgf_client_module.SelectionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "highlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.SequenceNetworkSyncSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PauseActivated", 
    "PauseDeactivated", 
    "Reactions", 
    "SequenceActivated", 
    "SequenceDeactivated", 
    "SequenceSyncIterate", 
    "SnapshotActivated", 
    "SnapshotDeactivated", 
    "_SequenceNetworkSyncSystem__syncLayer", 
    "_SequenceNetworkSyncSystem__syncSequence", 
    "_SequenceNetworkSyncSystem__trySyncActiveLayerIdx", 
    "_SequenceNetworkSyncSystem__trySyncTransition", 
    "_SequenceNetworkSyncSystem__updateTime", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncLayer

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncSequence

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncActiveLayerIdx

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncTransition

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__updateTime

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SequenceNetworkSyncSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SerialNumberComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "counterValue", 
    "decalComponent", 
    "decalCount", 
    "domain", 
    "editorTitle", 
    "splitNumber"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.SerialNumberComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_NUMBER", 
    "DecalAccess", 
    "EntityGOSyncAccess", 
    "NumberActivated", 
    "Reactions", 
    "SwitcherActivated", 
    "_SerialNumberComponentSystem__getSerialNumberValue", 
    "_SerialNumberComponentSystem__getVehicle", 
    "_SerialNumberComponentSystem__onLoaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__getSerialNumberValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__getVehicle

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__onLoaded

- Kind: method
- Signature: (self, counterValue, root, _, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "counterValue", 
      "root", 
      "_", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SerialNumberComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SerialNumberSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "getPrefabPath", 
    "lamp3digits", 
    "lamp4digits", 
    "lamp5digits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.SerialNumberSwitcher.getPrefabPath

- Kind: method
- Signature: (self, counterValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counterValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ShotColorTransmissionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "endValue", 
    "materialParam", 
    "startValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ShotReceiverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EffectAccess", 
    "ExplosionAccess", 
    "MaterialAccess", 
    "Reactions", 
    "ShotActivated", 
    "ShotDeactivated", 
    "SoundAccess", 
    "_ShotReceiverSystem__onShot", 
    "_ShotReceiverSystem__processEffect", 
    "_ShotReceiverSystem__processExplosion", 
    "_ShotReceiverSystem__processSound", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__onShot

- Kind: method
- Signature: (self, go, hitPoint, hitDir, speed, normal, shotID, effectIndex, prefabEffectIndex, shellType, shellCaliber, matKind, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ShotReceiverSystem", 
  "signature_details": {
    "arg_count": 13, 
    "argument_names": [
      "self", 
      "go", 
      "hitPoint", 
      "hitDir", 
      "speed", 
      "normal", 
      "shotID", 
      "effectIndex", 
      "prefabEffectIndex", 
      "shellType", 
      "shellCaliber", 
      "matKind", 
      "damagedDestructibles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ShotsReceiver.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processEffect

- Kind: method
- Signature: (self, gameObject, shot, effectPath, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ShotReceiverSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "shot", 
      "effectPath", 
      "transform"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ShotsReceiver.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processExplosion

- Kind: method
- Signature: (self, gameObject, shot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ShotReceiverSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "shot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ShotsReceiver.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processSound

- Kind: method
- Signature: (self, gameObject, shot, soundPath, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ShotReceiverSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "shot", 
      "soundPath", 
      "transform"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ShotsReceiver.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ShotReceiverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ShotReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ShotsReceiver.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ShotsReceiver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "editorTitle", 
    "receiveShot"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### cgf_components.cgf_client_module.ShotsReceiver.receiveShot

- Kind: method
- Signature: (self, hitPoint, hitDir, speed, normal, shotID, effectIndex, prefabEffectIndex, shellType, shellCaliber, matKind, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ShotsReceiver", 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "self", 
      "hitPoint", 
      "hitDir", 
      "speed", 
      "normal", 
      "shotID", 
      "effectIndex", 
      "prefabEffectIndex", 
      "shellType", 
      "shellCaliber", 
      "matKind", 
      "damagedDestructibles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ShotsReceiver.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SiegeEffectsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "SIEGE_IMPULSE", 
    "SIEGE_PROGRESS_NAME", 
    "SIEGE_START_NAME", 
    "_SiegeEffectsController__shake", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "tick", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.SiegeEffectsController._SiegeEffectsController__shake

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SiegeEffectsController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SiegeEffectsController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SiegeEffectsController.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.SoundOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachToGO", 
    "delay", 
    "domain", 
    "editorTitle", 
    "group", 
    "soundPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.SoundOnShotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "soundPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.StagedJetBoostersComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.StagedJetBoostersComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.StagedJetBoostersComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/staged_jet_boosters.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.StateMachineNetworkSyncSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Reactions", 
    "StateMachineIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.StateMachineNetworkSyncSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.StateMachineNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StateMachineNetworkSync.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.StatisticDisplayComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "delayList", 
    "domain", 
    "editorTitle", 
    "trackedStatistic"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Reactions", 
    "_SOUND3D_SPOTTED_VEHICLE_HIT", 
    "_SOUND3D_UNSPOTTED_VEHICLE_HIT", 
    "_SOUND_SPOTTED_VEHICLE_HIT_PC", 
    "_SOUND_UNSPOTTED_VEHICLE_HIT_PC", 
    "_STATE_VEHICLE_HIT_PC_GROUP", 
    "_STATE_VEHICLE_HIT_PC_GROUP_OFF", 
    "_STATE_VEHICLE_HIT_PC_GROUP_ON", 
    "_TargetDesignatorSoundSystem__isEnemyVehicle", 
    "_TargetDesignatorSoundSystem__onSpottingIndicatorAction", 
    "_TargetDesignatorSoundSystem__onStaticMarkerAdded", 
    "_TargetDesignatorSoundSystem__onVehicleFeedbackReceived", 
    "_TargetDesignatorSoundSystem__onVehiclePassengerUpdate", 
    "_TargetDesignatorSoundSystem__onVehiclePassengerUpdating", 
    "_TargetDesignatorSoundSystem__play3DSound", 
    "_TargetDesignatorSoundSystem__playGlobalSound", 
    "_TargetDesignatorSoundSystem__sessionProvider", 
    "_TargetDesignatorSoundSystem__setGlobalState", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__isEnemyVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onSpottingIndicatorAction

- Kind: method
- Signature: (self, detectionType, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onStaticMarkerAdded

- Kind: method
- Signature: (self, _, __, position, locationMarkerSubtype, *___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "_", 
      "__", 
      "position", 
      "locationMarkerSubtype"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdate

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdating

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__play3DSound

- Kind: method
- Signature: (cls, eventName, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "eventName", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__playGlobalSound

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__setGlobalState

- Kind: method
- Signature: (cls, stateGroup, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "stateGroup", 
      "stateName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/target_designator_manager.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Reactions", 
    "TemperatureControllerAccess", 
    "TemperatureGunActivated", 
    "TemperatureGunDeactivated", 
    "TemperatureGunIterate", 
    "_TemperatureGunMechanicSystem__getTemperatureGunProgress", 
    "_TemperatureGunMechanicSystem__resolveController", 
    "_TemperatureGunMechanicSystem__setGunTemperature", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__getTemperatureGunProgress

- Kind: method
- Signature: (cls, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__resolveController

- Kind: method
- Signature: (self, rtpc, go, controllerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rtpc", 
      "go", 
      "controllerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__setGunTemperature

- Kind: method
- Signature: (cls, rtpc, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "rtpc", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AnimatorAccess", 
    "Reactions", 
    "StatisticActivated", 
    "StatisticsIterate", 
    "StatisticsUpdateIterate", 
    "_TrackedStatisticComponentSystem__availableStats", 
    "_TrackedStatisticComponentSystem__hangarSpace", 
    "_TrackedStatisticComponentSystem__hangarUpdate", 
    "_TrackedStatisticComponentSystem__inBattleUpdate", 
    "_TrackedStatisticComponentSystem__onAvatarReady", 
    "_TrackedStatisticComponentSystem__onDossierResync", 
    "_TrackedStatisticComponentSystem__onVehicleStatisticsUpdate", 
    "_TrackedStatisticComponentSystem__sessionProvider", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update", 
    "updateCounterValue"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__hangarUpdate

- Kind: method
- Signature: (self, statisticDisplay, vehicle, decalComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "statisticDisplay", 
      "vehicle", 
      "decalComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__inBattleUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "statisticDisplay", 
      "vehicle", 
      "decalComponent", 
      "animatorCtx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onDossierResync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onVehicleStatisticsUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem.updateCounterValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "statisticDisplay", 
      "decalComponent", 
      "animatorCtx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.TriggerVSEComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "eventName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Reactions", 
    "TriggerActivated", 
    "TriggerDeactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/trigger_vse_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleAppearanceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.VehicleAppearanceModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.VehicleHealthObserverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ObserverActivated", 
    "ObserverDeactivated", 
    "Reactions", 
    "SwitcherAccess", 
    "VehicleAccess", 
    "_VehicleHealthObserverSystem__determineState", 
    "_VehicleHealthObserverSystem__onHealthChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.VehicleHealthObserverSystem._VehicleHealthObserverSystem__determineState

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleHealthObserverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_health_observer_manager.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleHealthObserverSystem._VehicleHealthObserverSystem__onHealthChanged

- Kind: method
- Signature: (self, vehicleID, newHealth, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleHealthObserverSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_health_observer_manager.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleHealthObserverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleHealthObserverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_health_observer_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "clear", 
    "destroy", 
    "domain", 
    "editorTitle", 
    "effect", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.initialize

- Kind: method
- Signature: (self, vehGO, effectMgrGo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehGO", 
      "effectMgrGo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EffectMgrAccess", 
    "NitroActivated", 
    "NitroDeactivated", 
    "NitroRemoved", 
    "Reactions", 
    "VehicleVarAccess", 
    "_changeAppliedNitroCount", 
    "_isVehicleValid", 
    "_onNitroActivated", 
    "_onNitroDeactivated", 
    "_setNitroEffect", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._changeAppliedNitroCount

- Kind: method
- Signature: (vehGo, varStorage, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehGo", 
      "varStorage", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._isVehicleValid

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._onNitroActivated

- Kind: method
- Signature: (self, go, component, vehVarAccess, effectMgrAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "go", 
      "component", 
      "vehVarAccess", 
      "effectMgrAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._onNitroDeactivated

- Kind: method
- Signature: (self, go, component, vehVarAccess, effectMgrAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "go", 
      "component", 
      "vehVarAccess", 
      "effectMgrAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._setNitroEffect

- Kind: method
- Signature: (effectMgr, nitro)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "effectMgr", 
      "nitro"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/vehicle_components/nitro.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "activate", 
    "changeCameraMode", 
    "changePlayerTarget", 
    "deactivate", 
    "domain", 
    "reattachCompoundModel", 
    "registerCompoundModel", 
    "unregisterCompoundModel", 
    "updatePlayerTarget", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.VehicleShadowManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowManager.changeCameraMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraMode", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowManager.changePlayerTarget

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStatic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowManager.reattachCompoundModel

- Kind: method
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "oldCompoundModel", 
      "newCompoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowManager.registerCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowManager.unregisterCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowManager.updatePlayerTarget

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ManagerActivated", 
    "ManagerDeactivated", 
    "Reactions", 
    "_VehicleShadowSystem__activateManager", 
    "_VehicleShadowSystem__deactivateManager", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.VehicleShadowSystem._VehicleShadowSystem__activateManager

- Kind: method
- Signature: (self, manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "manager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowSystem._VehicleShadowSystem__deactivateManager

- Kind: method
- Signature: (self, manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "manager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleShadowSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleStickersSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Reactions", 
    "ReceiverAccess", 
    "StickerActivated", 
    "StickerDeactivated", 
    "getReceiverId", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.VehicleStickersSystem.getReceiverId

- Kind: method
- Signature: (self, gameObject, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleStickersSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "partIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleStickersSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleStickersSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Reactions", 
    "Veh2CamAlignmentActivate", 
    "Veh2CamAlignmentIterate", 
    "_VehicleToCameraAlignmentSystem__alignCenters", 
    "_VehicleToCameraAlignmentSystem__getHangarVehicleCenter", 
    "_VehicleToCameraAlignmentSystem__handleResize", 
    "_VehicleToCameraAlignmentSystem__onCameraSwitched", 
    "_VehicleToCameraAlignmentSystem__projectViewportToWorld", 
    "_VehicleToCameraAlignmentSystem__waitAABBLoaded", 
    "_hangarSpace", 
    "alignCamera", 
    "getTargetPosition", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__alignCenters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__getHangarVehicleCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__handleResize

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__onCameraSwitched

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__projectViewportToWorld

- Kind: method
- Signature: (self, viewportPoint, depth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewportPoint", 
      "depth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__waitAABBLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.alignCamera

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.getTargetPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.WeatherZoneUINotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger", 
    "zoneType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ZoneHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "hintUniqName", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ZoneMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "duration", 
    "editorTitle", 
    "isActive", 
    "isVisibleOn3DScene", 
    "isVisibleOnMinimap", 
    "markerProgress", 
    "reduceDuration"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.cgf_client_module.ZoneMarker.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.ZoneMarker"
}

### cgf_components.cgf_client_module.ZoneMarker.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.cgf_client_module.ZoneMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/zone_components.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.ZoneMarker.markerProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.ZoneMarker"
}

### cgf_components.cgf_client_module.bonusCapsPredicate

- Kind: function
- Signature: (caps, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "caps", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.clientWorldsPredicate

- Kind: function
- Signature: (clientWorlds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clientWorlds"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/client_worlds_helpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.cgf_client_module.registerModule

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 144, 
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

- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem._AcceleratorStatusTrackerComponentSystem__update (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onProcess (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__getAccuracyStacksProgress (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__setAccuracyStacksRTPC (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCProcess (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ArenaCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArenaCameraSystem.getCameraTransform (Runtime class dictionary)
- cgf_components.cgf_client_module.ArenaCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArenaCameraSystem.onCameraAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ArenaCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArenaCameraSystem.onCameraRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ArenaCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArenaCameraSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ArenaCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ArmorInspectorComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem._clientColorSettingsChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem._registerAttachmentsUpdates (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem._retryPending (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem._setSettings (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem._show (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem._showImpl (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem._unregisterAttachmentsUpdates (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem.onRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ArmorInspectorSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ArtilleryFortColorComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.AssemblingStagesComponent — INHERITS → cgf_components.pm30_hangar_components.Stages (Runtime class __bases__)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.changeColor (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.colorSettingsChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.handleColorComponentAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.AuditionsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AuditionsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.AuditionsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.clear (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.subscribe (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._activate (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._onActivated (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._shouldBeActive (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._updateHierarchy (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem — DECLARES_METHOD → cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem — DECLARES_METHOD → cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem._clientColorSettingsChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.onRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ChangeModelOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClickSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClickSystem._onMouseDown (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClickSystem._onMouseUp (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClickSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClickSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ClickVSEComponentsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClickVSEComponentsSystem.handleComponentAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickVSEComponentsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClickVSEComponentsSystem.handleComponentRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickVSEComponentsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClickVSEComponentsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickVSEComponentsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientAbilitiesModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientArmorInspectorModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientCommonModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientKillCamModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientSelectableComponentsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClientSelectableComponentsSystem.handleOpenBrowserOnClickAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientSelectableComponentsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClientSelectableComponentsSystem.handleOpenBrowserOnClickRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientSelectableComponentsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ClientSelectableComponentsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientSelectableComponentsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientUiModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientVehicleAbilitiesModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientWorld — INHERITS → enum.IntEnum (Runtime class __bases__)
- cgf_components.cgf_client_module.ColorComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ColorSystem.handleColorComponentAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ColorSystem.processingHandler (Runtime class dictionary)
- cgf_components.cgf_client_module.ColorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ColorSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ColorSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CombatMarkerSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CombatMarkerSystem.onAddedMarker (Runtime class dictionary)
- cgf_components.cgf_client_module.CombatMarkerSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CombatMarkerSystem.onRemovedMarker (Runtime class dictionary)
- cgf_components.cgf_client_module.CombatMarkerSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CombatMarkerSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CombatMarkerSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CombatMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__activateAppearance (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__deactivateAppearance (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__destroyAppearance (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.activate (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.getTrackStates (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.hasDebris (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.setVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksController.setVisible (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.CrashedTracksSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CrashedTracksSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.cgf_client_module.CrestMovingEffectsComponent.onMechanicComponentCatching (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.cgf_client_module.CrestMovingEffectsComponent.onMechanicComponentReleasing (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.cgf_client_module.CrestMovingEffectsComponent.onStateTransition (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__onStateChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__startMoving (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__stopActiveSound (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CrestMovingEffectsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- cgf_components.cgf_client_module.CustomEffectManagerSystem — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManagerSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManagerSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.activate (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.disableSelectors (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.enable (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.enableSelectors (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.getParameter (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.onGearUp (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.remapNode (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.setVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.setWheelsData (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_METHOD → cgf_components.cgf_client_module.CustomEffectManager.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager — DECLARES_PROPERTY → cgf_components.cgf_client_module.CustomEffectManager.variables (Runtime property descriptor)
- cgf_components.cgf_client_module.CustomEffectManager — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.DeathComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.DeathComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.DeathComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.DestructibleEntityStatesSystem — DECLARES_METHOD → cgf_components.cgf_client_module.DestructibleEntityStatesSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.DestructibleEntityStatesSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.DetachedTurretSystem — DECLARES_METHOD → cgf_components.cgf_client_module.DetachedTurretSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.DetachedTurretSystem — DECLARES_METHOD → cgf_components.cgf_client_module.DetachedTurretSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.DetachedTurretSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.EffectOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.EffectOnShotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.GFMarkersCreatorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.GFMarkersCreatorSystem.onMarkerAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.GFMarkersCreatorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.GFMarkersCreatorSystem.onMarkerRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.GFMarkersCreatorSystem — DECLARES_METHOD → cgf_components.cgf_client_module.GFMarkersCreatorSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.GFMarkersCreatorSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.GunAuditionsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.GunAuditionsSystem.onGunAuditionAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.GunAuditionsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.GunAuditionsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.GunAuditionsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarAppearanceSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarAppearanceSystem._HangarAppearanceSystem__activateAppearance (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarAppearanceSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarAppearanceSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarAppearanceSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarCameraModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.activateCamera (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.cameraExists (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.moveCamera (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.setMinDist (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.switchToTank (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarCameraSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarOperationsComponent — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsComponent.getOperationObject (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarOperationsModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.addTimer (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.getStagesForOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.getVehicleForOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.onHangarOperationAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.onHangarOperationRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.onSelectionAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.onSelectionRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.onVehicleClickAction (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.setStagesForOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.setVehicleGOForOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HangarOperationsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarSelectionModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HighlightComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HighlightSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlightSystem._HighlightSystem__edgeDetectDynamicModel (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlightSystem._HighlightSystem__enableGroupDraw (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlightSystem.onDynamicModelHighlightAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlightSystem.onDynamicModelHighlightRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlightSystem.onHighlightComponentRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlightSystem.onHoverAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlightSystem.onHoverRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlightSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HighlighterSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HighlighterSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlighterSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.activate (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.highlight (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.removeHighlight (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.resumeHighlight (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.setVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.setVehicleOwnership (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_METHOD → cgf_components.cgf_client_module.Highlighter.suspendHighlight (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter — DECLARES_PROPERTY → cgf_components.cgf_client_module.Highlighter.isDisabled (Runtime property descriptor)
- cgf_components.cgf_client_module.Highlighter — DECLARES_PROPERTY → cgf_components.cgf_client_module.Highlighter.isOn (Runtime property descriptor)
- cgf_components.cgf_client_module.Highlighter — DECLARES_PROPERTY → cgf_components.cgf_client_module.Highlighter.isSimpleEdge (Runtime property descriptor)
- cgf_components.cgf_client_module.Highlighter — DECLARES_PROPERTY → cgf_components.cgf_client_module.Highlighter.status (Runtime property descriptor)
- cgf_components.cgf_client_module.Highlighter — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HoverGroupSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverGroupSystem.onHoverAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverGroupSystem.onHoverRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverGroupSystem.onHoverSoundAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverGroupSystem.onHoverSoundRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverGroupSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HoverGroupTrackerComponent — DECLARES_METHOD → cgf_components.cgf_client_module.HoverGroupTrackerComponent.addHoveredGO (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupTrackerComponent — DECLARES_METHOD → cgf_components.cgf_client_module.HoverGroupTrackerComponent.removeHoveredGO (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HoverSoundComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HoverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverSystem._HoverSystem__getGameObjectUnderCursor (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverSystem.onIsHoveredAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverSystem.onIsHoveredRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverSystem.onIsSelectableRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverSystem.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HoverSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HoverableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HullAimingController — DECLARES_METHOD → cgf_components.cgf_client_module.HullAimingController.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingController — DECLARES_METHOD → cgf_components.cgf_client_module.HullAimingController.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingController — DECLARES_METHOD → cgf_components.cgf_client_module.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingController — DECLARES_METHOD → cgf_components.cgf_client_module.HullAimingController.setData (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingController — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HullAimingSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HullAimingSystem._HullAimingSystem__deactivateAiming (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingSystem — DECLARES_METHOD → cgf_components.cgf_client_module.HullAimingSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.IsHighlighted — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.IsHoveredComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem._KillCamVisualEffectComponentSystem__triggerReaction (Runtime class dictionary)
- cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyFlashMarkerVisibility — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyFlashMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersSystem._LobbyMarkersSystem__getMarkerView (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersSystem._LobbyMarkersSystem__getRootEntity (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersSystem.handleMarkerAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersSystem.handleMarkerRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__onHeroTankAction (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.handleVisibilityAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.handleVisibilityRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem — DECLARES_METHOD → cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterRandomEventZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterWeatherZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterZoneHint (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitRandomEventZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitWeatherZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitZoneHint (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onVehicleChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onVehicleLeaveWorld (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__subscribeTrigger (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__subscribeVehicleChanges (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__unsubscribeTrigger (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__unsubscribeVehicleChanges (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.MapZoneSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.NozzleActivationSyncComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.NozzleControllerComponentSystem.onAddedNozzle (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.NozzleControllerComponentSystem.onAddedSync (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.NozzleControllerComponentSystem.onRemovedNozzle (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.NozzleControllerComponentSystem.onRemovedSync (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.NozzleControllerComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.NozzleController — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarVehicleChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onEnterReaction (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onExitReaction (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onPrefabLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onVehicleLeaveWorld (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__removeActivePrefab (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__updatePlayerPrefab (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem.onRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — DECLARES_METHOD → cgf_components.cgf_client_module.OnPlayerInZoneSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.OpenBrowserOnClickComponent — DECLARES_METHOD → cgf_components.cgf_client_module.OpenBrowserOnClickComponent._OpenBrowserOnClickComponent__openBrowser (Runtime class dictionary)
- cgf_components.cgf_client_module.OpenBrowserOnClickComponent — DECLARES_METHOD → cgf_components.cgf_client_module.OpenBrowserOnClickComponent.doAction (Runtime class dictionary)
- cgf_components.cgf_client_module.OpenBrowserOnClickComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PersonalMissionsSelectionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PetModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PetPlaceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem._PetPrefabSystem__onServerSettingsChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem._createPet (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem._onPrefabLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem._removePet (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem._setRTPC (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem.onUpdatePetPlace (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PetPrefabSystem.updateActivePet (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.PostBattleBoardComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PostBattleModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PostBattleSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PostBattleSystem.applyArenaImage (Runtime class dictionary)
- cgf_components.cgf_client_module.PostBattleSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PostBattleSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.PostBattleSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PostBattleSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.PostBattleSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.PowerModeActiveProgressLayers — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__getPowerModeActiveProgress (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__requestActiveProgressLayer (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__setEnginePowerMode (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PowerModeMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.PowerModeMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.PowerModeRTPCComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.RTPCComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.RTPCComponentSystem.getVehicleComponentForRTPC (Runtime class dictionary)
- cgf_components.cgf_client_module.RTPCComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.RTPCComponentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.RTPCComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.RTPCComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.RTPCComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.RandomEventZoneUINotification — DECLARES_METHOD → cgf_components.cgf_client_module.RandomEventZoneUINotification.isActive (Runtime class dictionary)
- cgf_components.cgf_client_module.RandomEventZoneUINotification — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__setRechargeableNitroRTPC (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.RechargeableNitroMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.RechargeableNitroMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.RechargeableNitroRTPCComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.RocketAccelerationStateListener — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.RocketAccelerationSystem — DECLARES_METHOD → cgf_components.cgf_client_module.RocketAccelerationSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.RocketAccelerationSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.RocketAccelerationTerrainEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SelectionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncLayer (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncSequence (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncActiveLayerIdx (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncTransition (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__updateTime (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SequenceNetworkSyncSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.SerialNumberComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__getSerialNumberValue (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__getVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__onLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.SerialNumberComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.SerialNumberComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SerialNumberSwitcher — DECLARES_METHOD → cgf_components.cgf_client_module.SerialNumberSwitcher.getPrefabPath (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ShotColorTransmissionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ShotReceiverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__onShot (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processEffect (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processExplosion (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processSound (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.ShotReceiverSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ShotsReceiver — DECLARES_METHOD → cgf_components.cgf_client_module.ShotsReceiver.receiveShot (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotsReceiver — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- cgf_components.cgf_client_module.SiegeEffectsController — DECLARES_METHOD → cgf_components.cgf_client_module.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- cgf_components.cgf_client_module.SiegeEffectsController — DECLARES_METHOD → cgf_components.cgf_client_module.SiegeEffectsController.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.SiegeEffectsController — DECLARES_METHOD → cgf_components.cgf_client_module.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.SiegeEffectsController — DECLARES_METHOD → cgf_components.cgf_client_module.SiegeEffectsController.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.SiegeEffectsController — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SoundOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SoundOnShotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.StagedJetBoostersComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.StagedJetBoostersComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.StagedJetBoostersComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.StateMachineNetworkSyncSystem — DECLARES_METHOD → cgf_components.cgf_client_module.StateMachineNetworkSyncSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.StateMachineNetworkSyncSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.StatisticDisplayComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__isEnemyVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onSpottingIndicatorAction (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onStaticMarkerAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehicleFeedbackReceived (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdating (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__play3DSound (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__playGlobalSound (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__setGlobalState (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TargetDesignatorSoundSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__getTemperatureGunProgress (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__resolveController (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__setGunTemperature (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TemperatureGunMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TemperatureGunMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__hangarUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__inBattleUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onDossierResync (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onVehicleStatisticsUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TrackedStatisticComponentSystem.updateCounterValue (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.TriggerVSEComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem — DECLARES_METHOD → cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleAppearanceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleAppearanceModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleHealthObserverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleHealthObserverSystem._VehicleHealthObserverSystem__determineState (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleHealthObserverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleHealthObserverSystem._VehicleHealthObserverSystem__onHealthChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleHealthObserverSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleHealthObserverSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleHealthObserverSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._changeAppliedNitroCount (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._isVehicleValid (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._onNitroActivated (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._onNitroDeactivated (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._setNitroEffect (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.clear (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.initialize (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleShadowManager — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowManager.activate (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowManager.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleShadowSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowSystem._VehicleShadowSystem__activateManager (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowSystem._VehicleShadowSystem__deactivateManager (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleShadowSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleStickersSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleStickersSystem.getReceiverId (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleStickersSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleStickersSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleStickersSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__alignCenters (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__getHangarVehicleCenter (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__handleResize (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__onCameraSwitched (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__projectViewportToWorld (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__waitAABBLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.alignCamera (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.getTargetPosition (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — DECLARES_METHOD → cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.WeatherZoneUINotification — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ZoneHint — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ZoneMarker — DECLARES_METHOD → cgf_components.cgf_client_module.ZoneMarker.isActive (Runtime class dictionary)
- cgf_components.cgf_client_module.ZoneMarker — DECLARES_PROPERTY → cgf_components.cgf_client_module.ZoneMarker.duration (Runtime property descriptor)
- cgf_components.cgf_client_module.ZoneMarker — DECLARES_PROPERTY → cgf_components.cgf_client_module.ZoneMarker.markerProgress (Runtime property descriptor)
- cgf_components.cgf_client_module.ZoneMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.cgf_client_module — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.cgf_client_module — IMPORTS → CameraComponents (Runtime module namespace reference)
- cgf_components.cgf_client_module — IMPORTS → CgfStateMachine (Runtime module namespace reference)
- cgf_components.cgf_client_module — IMPORTS → GenericComponents (Runtime module namespace reference)
- cgf_components.cgf_client_module — IMPORTS → GpuDecals (Runtime module namespace reference)
- cgf_components.cgf_client_module — IMPORTS → Vehicular (Runtime module namespace reference)
- cgf_components.cgf_client_module — IMPORTS → cgf_components (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:26Z | runtime_introspection | Read-only REPL inventory: 540 symbols and 543 relationships.
