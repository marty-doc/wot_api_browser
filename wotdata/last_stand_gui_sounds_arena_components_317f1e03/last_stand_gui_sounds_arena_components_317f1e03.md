# last_stand.gui.sounds.arena_components runtime API

- Module: last_stand.gui.sounds.arena_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:55Z
- Symbols: 170
- Resources: 0

## Runtime symbols

### last_stand.gui.sounds.arena_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BattleEquipmentPanelSounds", 
    "BattleMusic", 
    "BigWorld", 
    "CONVOY_PROGRESS_RTPC", 
    "DeathZoneSounds", 
    "EQUIPMENT_STAGES", 
    "IBattleSessionProvider", 
    "INVALID_PHASE", 
    "LSArenaPhasesComponent", 
    "LSBattleMusic", 
    "LSConvoySounds", 
    "LSEquipmentPanelSounds", 
    "LSPersonalDeathZoneSounds", 
    "LSPostMortemSounds", 
    "LSStaticDeathZoneSounds", 
    "LSTeamFightVoiceovers", 
    "LSVoiceovers", 
    "LastStandVO", 
    "PLAYERS_TEAM", 
    "PersonalDeathZoneAbilityBossState", 
    "PersonalDeathZoneSounds", 
    "PostMortemSounds", 
    "SoundComponentBase", 
    "StaticDeathZone", 
    "VEHICLE_VIEW_STATE", 
    "VehicleRespawnComponent", 
    "WWISE", 
    "_LS_EMPTY_SLOT", 
    "_LS_EQUIPMENT", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "playSound", 
    "playVoiceover"
  ]
}

### last_stand.gui.sounds.arena_components.ARENA_PERIOD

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

### last_stand.gui.sounds.arena_components.BATTLE_CTRL_ID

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

### last_stand.gui.sounds.arena_components.BattleEquipmentPanelSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVATE", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.arena_components.BattleMusic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BOTS_DESTROYED", 
    "WAVE_STARTED", 
    "WIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.arena_components.CONVOY_PROGRESS_RTPC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.arena_components.DeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DAMAGE", 
    "ENTER", 
    "LEAVE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.IBattleSessionProvider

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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider", 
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

### last_stand.gui.sounds.arena_components.INVALID_PHASE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInstant"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSBattleMusic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_changeMusicByEnemiesInfo", 
    "_onEnemiesInfoChanged", 
    "_playMusic", 
    "onAvatarReady", 
    "onDestroy", 
    "onPhaseChanged"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.arena_components.LSBattleMusic._changeMusicByEnemiesInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSBattleMusic._onEnemiesInfoChanged

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSBattleMusic._playMusic

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSBattleMusic.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSBattleMusic.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSBattleMusic.onPhaseChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSConvoySounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONVOY_PROGRESS_FINISH_VALUE", 
    "CONVOY_PROGRESS_START_VALUE", 
    "_onConvoyDistanceIndicatorChanged", 
    "_onConvoyStatusChanged", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.arena_components.LSConvoySounds._onConvoyDistanceIndicatorChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSConvoySounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSConvoySounds._onConvoyStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSConvoySounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSConvoySounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSConvoySounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSConvoySounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSConvoySounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_EQUIPMENT_STAGES", 
    "_checkEquipmentState", 
    "_clearCB", 
    "_getPlayerVehicleSoulsContainer", 
    "_isAbilityReady", 
    "_isEmptySlot", 
    "_isLSEquipment", 
    "_isPlayerAlive", 
    "_onEquipmentUpdated", 
    "_onHandleEquipmentPressed", 
    "_onSoulsChanged", 
    "_onVehicleStateUpdated", 
    "_play", 
    "_playOnNextTick", 
    "_updateAbilities", 
    "onAvatarReady", 
    "onDestroy", 
    "vehicle"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._checkEquipmentState

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._clearCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isAbilityReady

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isEmptySlot

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isLSEquipment

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isPlayerAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onEquipmentUpdated

- Kind: method
- Signature: (self, _, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onHandleEquipmentPressed

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onSoulsChanged

- Kind: method
- Signature: (self, newCount, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newCount", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._play

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._playOnNextTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._updateAbilities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onPlayerEnteredDeathZone", 
    "_onPlayerLeftDeathZone", 
    "_personalDeathZonesCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._personalDeathZonesCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds"
}

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSPostMortemSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onPostMortemSwitched", 
    "_onVehicleRespawned", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.arena_components.LSPostMortemSounds._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPostMortemSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSPostMortemSounds._onVehicleRespawned

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPostMortemSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSPostMortemSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPostMortemSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSPostMortemSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPostMortemSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onVehicleReceiveDamageByDeathZone", 
    "_onVehicleStateUpdated", 
    "onAvatarReady", 
    "onDestroy", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone

- Kind: method
- Signature: (self, zoneId, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneId", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds._onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, deathZoneState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "deathZoneState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAlliesAliveCount", 
    "_onArenaVehicleKilled", 
    "arenaDP", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers._getAlliesAliveCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers._onArenaVehicleKilled

- Kind: method
- Signature: (self, vehicleID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.arenaDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers"
}

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSVoiceovers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onArenaPeriodChaned", 
    "_onEnemiesInfoChanged", 
    "onAvatarReady", 
    "onDestroy", 
    "onPhaseChanged", 
    "oneMinuteLeft"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.arena_components.LSVoiceovers._onArenaPeriodChaned

- Kind: method
- Signature: (self, period, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSVoiceovers._onEnemiesInfoChanged

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSVoiceovers.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSVoiceovers.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSVoiceovers.onPhaseChanged

- Kind: method
- Signature: (self, activePhase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activePhase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LSVoiceovers.oneMinuteLeft

- Kind: method
- Signature: (self, lastPhase, isInDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lastPhase", 
      "isInDelta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LastStandVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ALLY_1_TANKS_LEFT", 
    "ALLY_2_TANKS_LEFT", 
    "ALLY_3_TANKS_LEFT", 
    "ALLY_4_TANKS_LEFT", 
    "BATTLE_STARTED", 
    "LOSE", 
    "ONE_MINUTE_LEFT", 
    "PLAYER_DEAD", 
    "WAVE_2_STARTED", 
    "WAVE_3_STARTED", 
    "WAVE_4_STARTED", 
    "WAVE_5_STARTED", 
    "WAVE_FINISHED", 
    "WIN", 
    "getAllyTanksLeftVO", 
    "getWaveStartedVO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.arena_components.LastStandVO.getAllyTanksLeftVO

- Kind: method
- Signature: (cls, alliesAliveCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LastStandVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "alliesAliveCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/sound_constants.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.LastStandVO.getWaveStartedVO

- Kind: method
- Signature: (cls, phase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.LastStandVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "phase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/sound_constants.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.PLAYERS_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.sounds.arena_components.PersonalDeathZoneAbilityBossState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ENTER", 
    "EXIT", 
    "GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.arena_components.PersonalDeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ACTIVATION", 
    "DEACTIVATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.arena_components.PostMortemSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "OFF", 
    "ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.arena_components.SoundComponentBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_sessionProvider", 
    "arenaPhases", 
    "clearAndDestroy", 
    "lsBattleGuiCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.sounds.arena_components.SoundComponentBase.arenaPhases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

### last_stand.gui.sounds.arena_components.SoundComponentBase.clearAndDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.SoundComponentBase.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

### last_stand.gui.sounds.arena_components.SoundComponentBase.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.SoundComponentBase.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.SoundComponentBase.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

### last_stand.gui.sounds.arena_components.StaticDeathZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_StaticDeathZone__setCallbackOnLeaveDeathZone", 
    "_createMarker", 
    "_getVehicleUnderFire", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onLeaveDeathZone", 
    "_playDamageEffect", 
    "_removeMarker", 
    "_updateVehicleUnderFire", 
    "getClosestPoint", 
    "isAvatarReady", 
    "masks", 
    "onActiveChanged", 
    "onDamage", 
    "onDeathZoneDamage", 
    "onDeathZoneNotification", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onEntityEnteredInZone", 
    "onEntityLeftZone", 
    "onLeaveWorld", 
    "onVehicleEntered", 
    "onVehicleLeft", 
    "sessionProvider", 
    "set_isActive", 
    "visual"
  ], 
  "bases": [
    "LimitedVisibilityEntity.LimitedVisibilityEntity"
  ]
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._StaticDeathZone__setCallbackOnLeaveDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._createMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._getVehicleUnderFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._onAvatarVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._onLeaveDeathZone

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._playDamageEffect

- Kind: method
- Signature: (self, vehicleId, vfx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "vfx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._removeMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone._updateVehicleUnderFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.getClosestPoint

- Kind: method
- Signature: (self, pos, searchRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "searchRadius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.masks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.onActiveChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.onDeathZoneDamage

- Kind: method
- Signature: (self, vehicleId, vfx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "vfx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.onDeathZoneNotification

- Kind: method
- Signature: (self, show, entityID, timeToStrike, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "show", 
      "entityID", 
      "timeToStrike", 
      "waveDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.onEntityEnteredInZone

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.onEntityLeftZone

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.set_isActive

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.StaticDeathZone.visual

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

### last_stand.gui.sounds.arena_components.VEHICLE_VIEW_STATE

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

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent._onVehicleAppeared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent._respawnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.chooseSpawnGroup

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.set_respawnState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.set_spawnTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.waitForRespawnReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components._LS_EMPTY_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.arena_components._LS_EQUIPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.arena_components.g_playerEvents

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

### last_stand.gui.sounds.arena_components.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.arena_components.playVoiceover

- Kind: function
- Signature: (voiceover)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "voiceover"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 27, 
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

- last_stand.gui.sounds.arena_components.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.BattleEquipmentPanelSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.BattleMusic — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.DeathZoneSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES — DECLARES_METHOD → last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSBattleMusic — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSBattleMusic._changeMusicByEnemiesInfo (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSBattleMusic._onEnemiesInfoChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSBattleMusic._playMusic (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSBattleMusic.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSBattleMusic.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSBattleMusic.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSConvoySounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSConvoySounds._onConvoyDistanceIndicatorChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSConvoySounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSConvoySounds._onConvoyStatusChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSConvoySounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSConvoySounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSConvoySounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSConvoySounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSConvoySounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._checkEquipmentState (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._clearCB (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isAbilityReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isEmptySlot (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isLSEquipment (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isPlayerAlive (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onEquipmentUpdated (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onHandleEquipmentPressed (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onSoulsChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._play (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._playOnNextTick (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._updateAbilities (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.vehicle (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._personalDeathZonesCtrl (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSPostMortemSounds._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSPostMortemSounds._onVehicleRespawned (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSPostMortemSounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSPostMortemSounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers._getAlliesAliveCount (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers._onArenaVehicleKilled (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.arenaDP (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSVoiceovers._onArenaPeriodChaned (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSVoiceovers._onEnemiesInfoChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSVoiceovers.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSVoiceovers.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSVoiceovers.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LSVoiceovers.oneMinuteLeft (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LastStandVO — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LastStandVO.getAllyTanksLeftVO (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LastStandVO — DECLARES_METHOD → last_stand.gui.sounds.arena_components.LastStandVO.getWaveStartedVO (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LastStandVO — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.PersonalDeathZoneAbilityBossState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.PersonalDeathZoneSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.PostMortemSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.arena_components.SoundComponentBase.clearAndDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.arena_components.SoundComponentBase.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.arena_components.SoundComponentBase.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.SoundComponentBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.SoundComponentBase.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.SoundComponentBase.parent (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.SoundComponentBase — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._StaticDeathZone__setCallbackOnLeaveDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._createMarker (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._getVehicleUnderFire (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._onAvatarVehicleChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._onLeaveDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._playDamageEffect (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._removeMarker (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone._updateVehicleUnderFire (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.getClosestPoint (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.onDeathZoneDamage (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.onDeathZoneNotification (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.onDynamicComponentCreated (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.onEnterWorld (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.onEntityEnteredInZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.onEntityLeftZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.onLeaveWorld (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_METHOD → last_stand.gui.sounds.arena_components.StaticDeathZone.set_isActive (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.StaticDeathZone.isAvatarReady (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.StaticDeathZone.masks (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.StaticDeathZone.onActiveChanged (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.StaticDeathZone — DECLARES_PROPERTY → last_stand.gui.sounds.arena_components.StaticDeathZone.visual (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.StaticDeathZone — INHERITS → LimitedVisibilityEntity.LimitedVisibilityEntity (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — DECLARES_METHOD → last_stand.gui.sounds.arena_components.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.sounds.arena_components — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.sounds.arena_components — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.sounds.arena_components — IMPORTS → WWISE (Runtime module namespace reference)
- last_stand.gui.sounds.arena_components — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:55Z | runtime_introspection | Read-only REPL inventory: 170 symbols and 163 relationships.
