# cgf_components.stats_display_components runtime API

- Module: cgf_components.stats_display_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:50Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### cgf_components.stats_display_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AnimatorComponent", 
    "BONUS_CAPS", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DecalComponent", 
    "DelayDisplayUpdater", 
    "IBattleSessionProvider", 
    "IHangarSpace", 
    "MAGNITUDE_SYMBOL_LIST", 
    "OVERFLOW_SYMBOL", 
    "StatTrackerStatistic", 
    "StatisticDisplayComponent", 
    "TrackedStatisticComponentSystem", 
    "_isAvatarReady", 
    "_logger", 
    "absolute_import", 
    "adjustToAllowedStatTrackerNumber", 
    "dependency", 
    "displaySymbolsIterator", 
    "division", 
    "findParentVehicle", 
    "g_playerEvents", 
    "getStatTrackersVehicleStats", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "isPlayerExist", 
    "logging", 
    "math", 
    "numberStatsFormatter", 
    "registerComponent", 
    "roundDown", 
    "typing", 
    "vehicleKillsStatsGetter"
  ]
}

### cgf_components.stats_display_components.AnimatorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "addEventReaction", 
    "getDuration", 
    "getDurationByName", 
    "getStateNodeName", 
    "isPlaying", 
    "isPlayingByName", 
    "removeEventReaction", 
    "reset", 
    "setBoolParam", 
    "setFloatParam", 
    "setIntParam", 
    "setTrigger", 
    "start", 
    "startLayer", 
    "startLayerByIndex", 
    "startLayerByName", 
    "startTime", 
    "stop", 
    "stopLayer", 
    "stopLayerByIndex", 
    "stopLayerByName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.stats_display_components.AnimatorComponent.addEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addEventReaction(self: GenericComponents.AnimatorComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addEventReaction(self: GenericComponents.AnimatorComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.getDuration

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDuration(self: GenericComponents.AnimatorComponent, index: int = 0) -> float


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDuration(self: GenericComponents.AnimatorComponent, index: int = 0) -> float\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.getDurationByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> float


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> float\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.getStateNodeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStateNodeName(self: GenericComponents.AnimatorComponent, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getStateNodeName(self: GenericComponents.AnimatorComponent, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.isPlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlaying(self: GenericComponents.AnimatorComponent) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlaying(self: GenericComponents.AnimatorComponent) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.isPlayingByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlayingByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlayingByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.removeEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeEventReaction(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeEventReaction(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GenericComponents.AnimatorComponent, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GenericComponents.AnimatorComponent, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.setBoolParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBoolParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBoolParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.setFloatParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setFloatParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: float, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setFloatParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: float, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.setIntParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIntParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: int, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIntParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: int, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.setTrigger

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTrigger(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool = True, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTrigger(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool = True, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.AnimatorComponent, startTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.AnimatorComponent, startTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.startLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.startLayerByIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayerByIndex(self: GenericComponents.AnimatorComponent, index: int, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayerByIndex(self: GenericComponents.AnimatorComponent, index: int, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.startLayerByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayerByName(self: GenericComponents.AnimatorComponent, name: unicode, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayerByName(self: GenericComponents.AnimatorComponent, name: unicode, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

### cgf_components.stats_display_components.AnimatorComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.AnimatorComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.AnimatorComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.stopLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.stopLayerByIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayerByIndex(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayerByIndex(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.AnimatorComponent.stopLayerByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayerByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayerByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.BONUS_CAPS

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

### cgf_components.stats_display_components.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS", 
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

### cgf_components.stats_display_components.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS", 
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

### cgf_components.stats_display_components.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS", 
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

### cgf_components.stats_display_components.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS", 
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

### cgf_components.stats_display_components.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS", 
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

### cgf_components.stats_display_components.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.stats_display_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

### cgf_components.stats_display_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

### cgf_components.stats_display_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

### cgf_components.stats_display_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

### cgf_components.stats_display_components.DecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getStickerCount", 
    "partHandle", 
    "receiver", 
    "receiverId", 
    "setCounterStickerValue"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.stats_display_components.DecalComponent.getStickerCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStickerCount(self: GenericComponents.DecalComponent) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.DecalComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getStickerCount(self: GenericComponents.DecalComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.DecalComponent.partHandle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.DecalComponent"
}

### cgf_components.stats_display_components.DecalComponent.receiver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.DecalComponent"
}

### cgf_components.stats_display_components.DecalComponent.receiverId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.stats_display_components.DecalComponent"
}

### cgf_components.stats_display_components.DecalComponent.setCounterStickerValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.DecalComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.stats_display_components.DelayDisplayUpdater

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

### cgf_components.stats_display_components.IBattleSessionProvider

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

### cgf_components.stats_display_components.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

### cgf_components.stats_display_components.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

### cgf_components.stats_display_components.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

### cgf_components.stats_display_components.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

### cgf_components.stats_display_components.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

### cgf_components.stats_display_components.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

### cgf_components.stats_display_components.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider", 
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

### cgf_components.stats_display_components.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.stats_display_components.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.OVERFLOW_SYMBOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgf_components.stats_display_components.StatTrackerStatistic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "KILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.stats_display_components.StatisticDisplayComponent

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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem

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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__hangarUpdate

- Kind: method
- Signature: (self, statisticDisplay, vehicle, decalComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__inBattleUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onDossierResync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onVehicleStatisticsUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components.TrackedStatisticComponentSystem.updateCounterValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem", 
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

### cgf_components.stats_display_components._isAvatarReady

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components._logger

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

### cgf_components.stats_display_components.adjustToAllowedStatTrackerNumber

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.displaySymbolsIterator

- Kind: function
- Signature: (formattedNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "formattedNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.findParentVehicle

- Kind: function
- Signature: (gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### cgf_components.stats_display_components.getStatTrackersVehicleStats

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.stats_display_components.isPlayerAccount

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
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.isPlayerAvatar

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

### cgf_components.stats_display_components.isPlayerExist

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
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.numberStatsFormatter

- Kind: function
- Signature: (value, digitLimit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "digitLimit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.registerComponent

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
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.roundDown

- Kind: function
- Signature: (value, digitAfterDecimal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "digitAfterDecimal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.stats_display_components.vehicleKillsStatsGetter

- Kind: function
- Signature: (vehicle, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/stats_display_components.py", 
    "first_line": 51, 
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

- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.addEventReaction (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.getDuration (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.getDurationByName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.getStateNodeName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.isPlaying (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.isPlayingByName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.removeEventReaction (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.reset (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.setBoolParam (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.setFloatParam (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.setIntParam (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.setTrigger (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.start (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.startLayer (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.startLayerByIndex (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.startLayerByName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.stop (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.stopLayer (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.stopLayerByIndex (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_METHOD → cgf_components.stats_display_components.AnimatorComponent.stopLayerByName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent — DECLARES_PROPERTY → cgf_components.stats_display_components.AnimatorComponent.startTime (Runtime property descriptor)
- cgf_components.stats_display_components.AnimatorComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.stats_display_components.BONUS_CAPS — DECLARES_METHOD → cgf_components.stats_display_components.BONUS_CAPS.check (Runtime class dictionary)
- cgf_components.stats_display_components.BONUS_CAPS — DECLARES_METHOD → cgf_components.stats_display_components.BONUS_CAPS.checkAll (Runtime class dictionary)
- cgf_components.stats_display_components.BONUS_CAPS — DECLARES_METHOD → cgf_components.stats_display_components.BONUS_CAPS.checkAny (Runtime class dictionary)
- cgf_components.stats_display_components.BONUS_CAPS — DECLARES_METHOD → cgf_components.stats_display_components.BONUS_CAPS.get (Runtime class dictionary)
- cgf_components.stats_display_components.BONUS_CAPS — DECLARES_METHOD → cgf_components.stats_display_components.BONUS_CAPS.init (Runtime class dictionary)
- cgf_components.stats_display_components.ComponentProperty — DECLARES_METHOD → cgf_components.stats_display_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.stats_display_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.stats_display_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.stats_display_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.stats_display_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.stats_display_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.stats_display_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.stats_display_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.stats_display_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.stats_display_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.DecalComponent — DECLARES_METHOD → cgf_components.stats_display_components.DecalComponent.getStickerCount (Runtime class dictionary)
- cgf_components.stats_display_components.DecalComponent — DECLARES_METHOD → cgf_components.stats_display_components.DecalComponent.setCounterStickerValue (Runtime class dictionary)
- cgf_components.stats_display_components.DecalComponent — DECLARES_PROPERTY → cgf_components.stats_display_components.DecalComponent.partHandle (Runtime property descriptor)
- cgf_components.stats_display_components.DecalComponent — DECLARES_PROPERTY → cgf_components.stats_display_components.DecalComponent.receiver (Runtime property descriptor)
- cgf_components.stats_display_components.DecalComponent — DECLARES_PROPERTY → cgf_components.stats_display_components.DecalComponent.receiverId (Runtime property descriptor)
- cgf_components.stats_display_components.DecalComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.stats_display_components.DelayDisplayUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_METHOD → cgf_components.stats_display_components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.stats_display_components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.stats_display_components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.stats_display_components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.stats_display_components.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.stats_display_components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.stats_display_components.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.destroy (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.getAnchorParams (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.init (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.refreshSpace (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.removeVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.spaceLoading (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.updateVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_METHOD → cgf_components.stats_display_components.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.inited (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.isModelLoaded (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.isPremium (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.space (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.spaceID (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.spaceInited (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.spacePath (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.videoCameraController (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — DECLARES_PROPERTY → cgf_components.stats_display_components.IHangarSpace.visibilityMask (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.StatTrackerStatistic — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.StatisticDisplayComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__hangarUpdate (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__inBattleUpdate (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onDossierResync (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onVehicleStatisticsUpdate (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem.update (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — DECLARES_METHOD → cgf_components.stats_display_components.TrackedStatisticComponentSystem.updateCounterValue (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.stats_display_components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.stats_display_components — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- cgf_components.stats_display_components — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.stats_display_components — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.stats_display_components — IMPORTS → helpers.dependency (Runtime module namespace reference)
- cgf_components.stats_display_components — IMPORTS → logging (Runtime module namespace reference)
- cgf_components.stats_display_components — IMPORTS → math (Runtime module namespace reference)
- cgf_components.stats_display_components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:50Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 128 relationships.
