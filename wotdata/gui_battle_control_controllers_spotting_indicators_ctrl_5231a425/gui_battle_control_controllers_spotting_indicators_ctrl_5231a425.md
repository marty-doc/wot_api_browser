# gui.battle_control.controllers.spotting_indicators_ctrl runtime API

- Module: gui.battle_control.controllers.spotting_indicators_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:36Z
- Symbols: 233
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.spotting_indicators_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "DIRECT_DETECTION_TYPE", 
    "Enum", 
    "Event", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ISpottingIndicator", 
    "ISpottingIndicatorsController", 
    "IndicatorAction", 
    "SPOTTING_INDICATORS_PRIORITY", 
    "SpottingIndicatorsController", 
    "Vehicle", 
    "_PRIORITY_BY_DETECTION_TYPE", 
    "_Replay", 
    "_TYPE", 
    "_logger", 
    "absolute_import", 
    "bindSpottingIndicator", 
    "createCtrl", 
    "g_playerEvents", 
    "g_replayEvents", 
    "instance", 
    "logging", 
    "partial", 
    "typing", 
    "unbindSpottingIndicator"
  ]
}

### gui.battle_control.controllers.spotting_indicators_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.spotting_indicators_ctrl.DIRECT_DETECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Event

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

### gui.battle_control.controllers.spotting_indicators_ctrl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Event", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EnabledType", 
    "ToggleType", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "bindSpottingIndicator", 
    "getControllerID", 
    "onSpottingIndicatorAction", 
    "unbindSpottingIndicator"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController.bindSpottingIndicator

- Kind: method
- Signature: (self, indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController.unbindSpottingIndicator

- Kind: method
- Signature: (self, indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.IndicatorAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIDE", 
    "PASS", 
    "SHOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_SpottingIndicatorsController__detectionType", 
    "_SpottingIndicatorsController__enabledByType", 
    "_SpottingIndicatorsController__onPostMortemSwitched", 
    "_SpottingIndicatorsController__onShowTimerCB", 
    "_SpottingIndicatorsController__prevControllingVehID", 
    "_SpottingIndicatorsController__showTimerID", 
    "_SpottingIndicatorsController__visToggleByType", 
    "_callOnSpottingIndicatorAction", 
    "_cancelShowTimer", 
    "_durationByType", 
    "_getIndicatorAction", 
    "_hideSpottingIndicator", 
    "_onObservedByEnemy", 
    "_onVehicleControlling", 
    "_showSpottingIndicator", 
    "_startShowTimer", 
    "_vehicleState", 
    "bindSpottingIndicator", 
    "onSpottingIndicatorAction", 
    "startControl", 
    "stopControl", 
    "unbindSpottingIndicator"
  ], 
  "bases": [
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController"
  ]
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._SpottingIndicatorsController__onPostMortemSwitched

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._SpottingIndicatorsController__onShowTimerCB

- Kind: method
- Signature: (self, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "detectionType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._callOnSpottingIndicatorAction

- Kind: method
- Signature: (self, detectionType, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._cancelShowTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._getIndicatorAction

- Kind: method
- Signature: (self, newDetectionType, isObserved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newDetectionType", 
      "isObserved"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._hideSpottingIndicator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._onObservedByEnemy

- Kind: method
- Signature: (self, detectionType, isObserved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "isObserved"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._showSpottingIndicator

- Kind: method
- Signature: (self, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "detectionType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._startShowTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController.bindSpottingIndicator

- Kind: method
- Signature: (self, indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController.unbindSpottingIndicator

- Kind: method
- Signature: (self, indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle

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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle", 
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

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle"
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_Replay__getLastEventTimeLeft", 
    "_Replay__onTimeWarpFinish", 
    "_Replay__onTimeWarpStart", 
    "_Replay__recordEvent", 
    "_Replay__stateTransitionEvents", 
    "_callOnSpottingIndicatorAction", 
    "_getIndicatorAction", 
    "_onVehicleControlling", 
    "_startShowTimer", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController"
  ]
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay._Replay__getLastEventTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay._Replay__onTimeWarpFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay._Replay__onTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay._Replay__recordEvent

- Kind: method
- Signature: (self, detectionType, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay._callOnSpottingIndicatorAction

- Kind: method
- Signature: (self, detectionType, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay._getIndicatorAction

- Kind: method
- Signature: (self, newDetectionType, isObserved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newDetectionType", 
      "isObserved"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay._startShowTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._Replay.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spotting_indicators_ctrl._Replay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl._TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

### gui.battle_control.controllers.spotting_indicators_ctrl._logger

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

### gui.battle_control.controllers.spotting_indicators_ctrl.bindSpottingIndicator

- Kind: function
- Signature: (indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.createCtrl

- Kind: function
- Signature: (setup, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "setup", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.g_playerEvents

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

### gui.battle_control.controllers.spotting_indicators_ctrl.g_replayEvents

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

### gui.battle_control.controllers.spotting_indicators_ctrl.instance

- Kind: function
- Signature: (class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spotting_indicators_ctrl.partial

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

### gui.battle_control.controllers.spotting_indicators_ctrl.unbindSpottingIndicator

- Kind: function
- Signature: (indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 102, 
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

- gui.battle_control.controllers.spotting_indicators_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.Enum — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Enum._convert (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.Event — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Event.clear (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController.bindSpottingIndicator (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController.unbindSpottingIndicator (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.IndicatorAction — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._SpottingIndicatorsController__onPostMortemSwitched (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._SpottingIndicatorsController__onShowTimerCB (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._callOnSpottingIndicatorAction (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._cancelShowTimer (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._getIndicatorAction (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._hideSpottingIndicator (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._onObservedByEnemy (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._onVehicleControlling (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._showSpottingIndicator (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController._startShowTimer (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController.bindSpottingIndicator (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController.unbindSpottingIndicator (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController — INHERITS → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicatorsController (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.addCameraCollider (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.addModel (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.collideSegmentExt (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.delModel (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.drawEdge (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getAimParams (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getBounds (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getDescr (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getExtraHitPoint (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getGunBurstParams (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getMasterVehID (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getMatinfo (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getOptionalDevices (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getServerGunAngles (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getSpeed (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getStunInfo (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.getVseContextInstance (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isAlive (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isOnFire (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onArenaDestroyed (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onDestroy (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onEnterWorld (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onExtraHitted (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onHealthChanged (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onLeaveWorld (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onPushed (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onStaticCollision (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.onVehiclePickup (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.refreshNationalVoice (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.reload (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.removeCameraCollider (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.removeEdge (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.resetProperties (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.respawnVehicle (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_burnoutLevel (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_damageStickers (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_disabledSwitches (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_dotEffect (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_engineMode (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_enhancements (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_health (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isCrewActive (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isHidden (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_isStrafing (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_perks (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_publicInfo (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_remoteCamera (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_setups (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_setupsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_siegeState (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_steeringAngles (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_stunInfo (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_vehPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_wheelsScroll (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.set_wheelsState (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.show (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showCollisionEffect (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showDamageFromShot (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showRammingEffect (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showShooting (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showSplashHitEffect (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.startGUIVisual (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.startVisual (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.stopGUIVisual (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.stopVisual (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.turnoffThrottle (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.updateLaserSight (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.updateStunInfo (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.activeGunIndexes (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.battleModifiers (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.dualGunIndex (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.events (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.hasMovingFlags (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.hasSpeedometer (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isEnteringWorld (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isMainMultiGun (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isPlayerTeam (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isScout (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isTurretDetached (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.label (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.maxHealth (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.speedInfo (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.twinGunIndexes (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.typeCompDescr (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay._Replay__getLastEventTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay._Replay__onTimeWarpFinish (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay._Replay__onTimeWarpStart (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay._Replay__recordEvent (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay._callOnSpottingIndicatorAction (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay._getIndicatorAction (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay._onVehicleControlling (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay._startShowTimer (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay.startControl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — DECLARES_METHOD → gui.battle_control.controllers.spotting_indicators_ctrl._Replay.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.spotting_indicators_ctrl._Replay — INHERITS → gui.battle_control.controllers.spotting_indicators_ctrl.SpottingIndicatorsController (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spotting_indicators_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.spotting_indicators_ctrl — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.spotting_indicators_ctrl — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.battle_control.controllers.spotting_indicators_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.spotting_indicators_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.spotting_indicators_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:36Z | runtime_introspection | Read-only REPL inventory: 233 symbols and 231 relationships.
