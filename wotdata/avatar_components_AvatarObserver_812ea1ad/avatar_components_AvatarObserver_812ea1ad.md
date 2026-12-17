# avatar_components.AvatarObserver runtime API

- Module: avatar_components.AvatarObserver
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:44Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### avatar_components.AvatarObserver

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AvatarObserver", 
    "BONUS_CAPS", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "Math", 
    "ObservedVehicleData", 
    "_OBSERVABLE_VIEWS", 
    "_STRATEGIC_VIEW", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "g_playerEvents", 
    "logging"
  ]
}

### avatar_components.AvatarObserver.AvatarObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_AvatarObserver__applyObserverModeChange", 
    "_AvatarObserver__getFPVControlMode", 
    "_AvatarObserver__resetFPVModeSwitching", 
    "_AvatarObserver__resetHighlightProperties", 
    "_AvatarObserver__setObserverFPVControlMode", 
    "_AvatarObserver__switchToObservedControlMode", 
    "clearObservedVehicleID", 
    "getObservedVehicleID", 
    "getObservedVehicleMatrix", 
    "getObservedVehicleStabilisedMatrix", 
    "getObservedVehicleTurretMatrix", 
    "getVehicleDescriptor", 
    "handleKey", 
    "isBecomeObserverAfterDeath", 
    "isFPVModeSwitching", 
    "isFollowWinner", 
    "observedVehicleData", 
    "observedVehicleID", 
    "observerSeesAll", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onEnterWorld", 
    "onVehicleChanged", 
    "setRemoteCamera", 
    "set_isObserverFPV", 
    "set_remoteCamera", 
    "switchObserverFPV", 
    "updateObservedVehicleData", 
    "vehicle_onAppearanceReady"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__applyObserverModeChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__getFPVControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__resetFPVModeSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__resetHighlightProperties

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__setObserverFPVControlMode

- Kind: method
- Signature: (self, observerFPVControlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observerFPVControlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__switchToObservedControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.clearObservedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.getObservedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.getObservedVehicleMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.getObservedVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.getObservedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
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
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.isBecomeObserverAfterDeath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.isFPVModeSwitching

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver"
}

### avatar_components.AvatarObserver.AvatarObserver.isFollowWinner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.observedVehicleData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver"
}

### avatar_components.AvatarObserver.AvatarObserver.observedVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver"
}

### avatar_components.AvatarObserver.AvatarObserver.observerSeesAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.onEnterWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.setRemoteCamera

- Kind: method
- Signature: (self, remoteCamera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "remoteCamera"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.set_isObserverFPV

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.set_remoteCamera

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.switchObserverFPV

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.updateObservedVehicleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.AvatarObserver.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.AvatarObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/AvatarObserver.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.AvatarObserver.BONUS_CAPS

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

### avatar_components.AvatarObserver.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.BONUS_CAPS", 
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

### avatar_components.AvatarObserver.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.BONUS_CAPS", 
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

### avatar_components.AvatarObserver.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.BONUS_CAPS", 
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

### avatar_components.AvatarObserver.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.BONUS_CAPS", 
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

### avatar_components.AvatarObserver.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.BONUS_CAPS", 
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

### avatar_components.AvatarObserver.CTRL_MODE_NAME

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

### avatar_components.AvatarObserver.CallbackDelayer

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

### avatar_components.AvatarObserver.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.CallbackDelayer", 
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

### avatar_components.AvatarObserver.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.CallbackDelayer", 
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

### avatar_components.AvatarObserver.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.CallbackDelayer", 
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

### avatar_components.AvatarObserver.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.CallbackDelayer", 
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

### avatar_components.AvatarObserver.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.CallbackDelayer", 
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

### avatar_components.AvatarObserver.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.AvatarObserver.CallbackDelayer", 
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

### avatar_components.AvatarObserver.ObservedVehicleData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "dispAngle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.AvatarObserver._logger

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

### avatar_components.AvatarObserver.defaultdict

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

### avatar_components.AvatarObserver.g_playerEvents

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__applyObserverModeChange (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__getFPVControlMode (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__resetFPVModeSwitching (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__resetHighlightProperties (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__setObserverFPVControlMode (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver._AvatarObserver__switchToObservedControlMode (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.clearObservedVehicleID (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.getObservedVehicleID (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.getObservedVehicleMatrix (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.getObservedVehicleStabilisedMatrix (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.getObservedVehicleTurretMatrix (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.getVehicleDescriptor (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.handleKey (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.isBecomeObserverAfterDeath (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.isFollowWinner (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.observerSeesAll (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.onBecomePlayer (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.onEnterWorld (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.onVehicleChanged (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.setRemoteCamera (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.set_isObserverFPV (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.set_remoteCamera (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.switchObserverFPV (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_METHOD → avatar_components.AvatarObserver.AvatarObserver.vehicle_onAppearanceReady (Runtime class dictionary)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_PROPERTY → avatar_components.AvatarObserver.AvatarObserver.isFPVModeSwitching (Runtime property descriptor)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_PROPERTY → avatar_components.AvatarObserver.AvatarObserver.observedVehicleData (Runtime property descriptor)
- avatar_components.AvatarObserver.AvatarObserver — DECLARES_PROPERTY → avatar_components.AvatarObserver.AvatarObserver.observedVehicleID (Runtime property descriptor)
- avatar_components.AvatarObserver.AvatarObserver — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- avatar_components.AvatarObserver.BONUS_CAPS — DECLARES_METHOD → avatar_components.AvatarObserver.BONUS_CAPS.check (Runtime class dictionary)
- avatar_components.AvatarObserver.BONUS_CAPS — DECLARES_METHOD → avatar_components.AvatarObserver.BONUS_CAPS.checkAll (Runtime class dictionary)
- avatar_components.AvatarObserver.BONUS_CAPS — DECLARES_METHOD → avatar_components.AvatarObserver.BONUS_CAPS.checkAny (Runtime class dictionary)
- avatar_components.AvatarObserver.BONUS_CAPS — DECLARES_METHOD → avatar_components.AvatarObserver.BONUS_CAPS.get (Runtime class dictionary)
- avatar_components.AvatarObserver.BONUS_CAPS — DECLARES_METHOD → avatar_components.AvatarObserver.BONUS_CAPS.init (Runtime class dictionary)
- avatar_components.AvatarObserver.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.AvatarObserver.CallbackDelayer — DECLARES_METHOD → avatar_components.AvatarObserver.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- avatar_components.AvatarObserver.CallbackDelayer — DECLARES_METHOD → avatar_components.AvatarObserver.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- avatar_components.AvatarObserver.CallbackDelayer — DECLARES_METHOD → avatar_components.AvatarObserver.CallbackDelayer.delayCallback (Runtime class dictionary)
- avatar_components.AvatarObserver.CallbackDelayer — DECLARES_METHOD → avatar_components.AvatarObserver.CallbackDelayer.destroy (Runtime class dictionary)
- avatar_components.AvatarObserver.CallbackDelayer — DECLARES_METHOD → avatar_components.AvatarObserver.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- avatar_components.AvatarObserver.CallbackDelayer — DECLARES_METHOD → avatar_components.AvatarObserver.CallbackDelayer.stopCallback (Runtime class dictionary)
- avatar_components.AvatarObserver.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- avatar_components.AvatarObserver.ObservedVehicleData — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.AvatarObserver.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- avatar_components.AvatarObserver — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- avatar_components.AvatarObserver — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- avatar_components.AvatarObserver — IMPORTS → BattleReplay (Runtime module namespace reference)
- avatar_components.AvatarObserver — IMPORTS → BigWorld (Runtime module namespace reference)
- avatar_components.AvatarObserver — IMPORTS → Math (Runtime module namespace reference)
- avatar_components.AvatarObserver — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:44Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 51 relationships.
