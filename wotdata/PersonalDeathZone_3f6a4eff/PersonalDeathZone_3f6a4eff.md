# PersonalDeathZone runtime API

- Module: PersonalDeathZone
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:15Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### PersonalDeathZone

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AreaOfEffect", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "Math", 
    "PersonalDeathZone", 
    "TRIGGER_NAME_PREFIX", 
    "TriggersManager", 
    "absolute_import", 
    "dependency", 
    "round_py2_style"
  ]
}

### PersonalDeathZone.AreaOfEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "MAX_LAG", 
    "_AreaOfEffect__destroyAreaGO", 
    "_AreaOfEffect__onAreaGOLoaded", 
    "_AreaOfEffect__onSettingsChanged", 
    "_AreaOfEffect__settingsCore", 
    "_adjustedDelay", 
    "_areaDestroy", 
    "_direction", 
    "_isAreaVisible", 
    "_isAttackerEnemy", 
    "_isMarkersManagerReady", 
    "_onMarkersCreated", 
    "_showArea", 
    "_showMarker", 
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "AreaOfEffect.EffectRunner"
  ]
}

### PersonalDeathZone.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect._adjustedDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

### PersonalDeathZone.AreaOfEffect._areaDestroy

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect._direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

### PersonalDeathZone.AreaOfEffect._isAreaVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect._isAttackerEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect._isMarkersManagerReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

### PersonalDeathZone.AreaOfEffect._onMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect._showArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect._showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

### PersonalDeathZone.AreaOfEffect.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.AreaOfEffect.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.BATTLE_CTRL_ID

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

### PersonalDeathZone.IBattleSessionProvider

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

### PersonalDeathZone.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

### PersonalDeathZone.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

### PersonalDeathZone.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

### PersonalDeathZone.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

### PersonalDeathZone.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

### PersonalDeathZone.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

### PersonalDeathZone.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider", 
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

### PersonalDeathZone.PersonalDeathZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_TRIGGER_DIRECTION_AXIS", 
    "_TRIGGER_EXIT_INTERVAL", 
    "_TRIGGER_NAME_TEMPLATE", 
    "_TRIGGER_SCALE", 
    "_TRIGGER_TYPE", 
    "_guiController", 
    "_guiSessionProvider", 
    "_hideMarker", 
    "_isOwnTrigger", 
    "_onVehicleKilled", 
    "_showMarker", 
    "adjustedDelay", 
    "delay", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "AreaOfEffect.AreaOfEffect", 
    "TriggersManager.ITriggerListener"
  ]
}

### PersonalDeathZone.PersonalDeathZone._guiController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

### PersonalDeathZone.PersonalDeathZone._hideMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.PersonalDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PersonalDeathZone.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.PersonalDeathZone._isOwnTrigger

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.PersonalDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PersonalDeathZone.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.PersonalDeathZone._onVehicleKilled

- Kind: method
- Signature: (self, victimID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.PersonalDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "victimID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/PersonalDeathZone.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### PersonalDeathZone.PersonalDeathZone._showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.PersonalDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PersonalDeathZone.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.PersonalDeathZone.adjustedDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

### PersonalDeathZone.PersonalDeathZone.delay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

### PersonalDeathZone.PersonalDeathZone.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.PersonalDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PersonalDeathZone.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.PersonalDeathZone.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.PersonalDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PersonalDeathZone.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.PersonalDeathZone.onTriggerActivated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.PersonalDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PersonalDeathZone.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.PersonalDeathZone.onTriggerDeactivated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PersonalDeathZone.PersonalDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PersonalDeathZone.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PersonalDeathZone.TRIGGER_NAME_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### PersonalDeathZone.round_py2_style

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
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

- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._areaDestroy (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._showArea (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect._showMarker (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_METHOD → PersonalDeathZone.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect — DECLARES_PROPERTY → PersonalDeathZone.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- PersonalDeathZone.AreaOfEffect — DECLARES_PROPERTY → PersonalDeathZone.AreaOfEffect._direction (Runtime property descriptor)
- PersonalDeathZone.AreaOfEffect — DECLARES_PROPERTY → PersonalDeathZone.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- PersonalDeathZone.AreaOfEffect — DECLARES_PROPERTY → PersonalDeathZone.AreaOfEffect.areaColor (Runtime property descriptor)
- PersonalDeathZone.AreaOfEffect — INHERITS → AreaOfEffect.EffectRunner (Runtime class __bases__)
- PersonalDeathZone.AreaOfEffect — INHERITS → BigWorld.Entity (Runtime class __bases__)
- PersonalDeathZone.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.exit (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.getCtx (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.start (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.stop (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_METHOD → PersonalDeathZone.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → PersonalDeathZone.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → PersonalDeathZone.IBattleSessionProvider.battleCache (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → PersonalDeathZone.IBattleSessionProvider.dynamic (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → PersonalDeathZone.IBattleSessionProvider.invitations (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → PersonalDeathZone.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → PersonalDeathZone.IBattleSessionProvider.shared (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- PersonalDeathZone.PersonalDeathZone — DECLARES_METHOD → PersonalDeathZone.PersonalDeathZone._hideMarker (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone — DECLARES_METHOD → PersonalDeathZone.PersonalDeathZone._isOwnTrigger (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone — DECLARES_METHOD → PersonalDeathZone.PersonalDeathZone._onVehicleKilled (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone — DECLARES_METHOD → PersonalDeathZone.PersonalDeathZone._showMarker (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone — DECLARES_METHOD → PersonalDeathZone.PersonalDeathZone.onEnterWorld (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone — DECLARES_METHOD → PersonalDeathZone.PersonalDeathZone.onLeaveWorld (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone — DECLARES_METHOD → PersonalDeathZone.PersonalDeathZone.onTriggerActivated (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone — DECLARES_METHOD → PersonalDeathZone.PersonalDeathZone.onTriggerDeactivated (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone — DECLARES_PROPERTY → PersonalDeathZone.PersonalDeathZone._guiController (Runtime property descriptor)
- PersonalDeathZone.PersonalDeathZone — DECLARES_PROPERTY → PersonalDeathZone.PersonalDeathZone.adjustedDelay (Runtime property descriptor)
- PersonalDeathZone.PersonalDeathZone — DECLARES_PROPERTY → PersonalDeathZone.PersonalDeathZone.delay (Runtime property descriptor)
- PersonalDeathZone.PersonalDeathZone — INHERITS → AreaOfEffect.AreaOfEffect (Runtime class __bases__)
- PersonalDeathZone.PersonalDeathZone — INHERITS → TriggersManager.ITriggerListener (Runtime class __bases__)
- PersonalDeathZone — IMPORTS → BigWorld (Runtime module namespace reference)
- PersonalDeathZone — IMPORTS → Math (Runtime module namespace reference)
- PersonalDeathZone — IMPORTS → TriggersManager (Runtime module namespace reference)
- PersonalDeathZone — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:15Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 71 relationships.
