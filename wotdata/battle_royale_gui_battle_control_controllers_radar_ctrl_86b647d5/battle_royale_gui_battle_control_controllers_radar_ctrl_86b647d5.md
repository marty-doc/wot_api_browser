# battle_royale.gui.battle_control.controllers.radar_ctrl runtime API

- Module: battle_royale.gui.battle_control.controllers.radar_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:03Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.radar_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "EventsSubscriber", 
    "IBattleSessionProvider", 
    "IRadarController", 
    "IRadarListener", 
    "IReplayRadarListener", 
    "RadarController", 
    "RadarReplayController", 
    "RadarResponseCode", 
    "ViewComponentsController", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "logging"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.ARENA_PERIOD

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

### battle_royale.gui.battle_control.controllers.radar_ctrl.BATTLE_CTRL_ID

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

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "activateRadar", 
    "addRuntimeView", 
    "removeRuntimeView", 
    "updateRadarReadiness", 
    "updateRadarReadinessTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.activateRadar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.addRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.removeRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.updateRadarReadiness

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReady"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.updateRadarReadinessTime

- Kind: method
- Signature: (self, radarReadinessTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarReadinessTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "radarActivated", 
    "radarActivationFailed", 
    "radarInfoReceived", 
    "radarIsReady", 
    "reset", 
    "startTimeOut", 
    "timeOutDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarActivated

- Kind: method
- Signature: (self, radarRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarRadius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarActivationFailed

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarInfoReceived

- Kind: method
- Signature: (self, radarInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReady"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.startTimeOut

- Kind: method
- Signature: (self, timeLeft, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.timeOutDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setCoolDownTimeSnapshot"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener.setCoolDownTimeSnapshot

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_RadarController__INITIAL_VALUE", 
    "_RadarController__callbackID", 
    "_RadarController__canActivate", 
    "_RadarController__cancelCallback", 
    "_RadarController__clearRadarData", 
    "_RadarController__dynamicViews", 
    "_RadarController__getRadarRadius", 
    "_RadarController__guiSessionProvider", 
    "_RadarController__notifyRadarActivated", 
    "_RadarController__onRadarInfoReceived", 
    "_RadarController__onUpdateObservedVehicleData", 
    "_RadarController__onVehicleEnterWorld", 
    "_RadarController__radarReadinessTime", 
    "_calcActualTime", 
    "_getRadarCooldownTotalTime", 
    "_iterAllListeners", 
    "_launchReloadCallback", 
    "_notifyRadarReloaded", 
    "_notifyTimeOutStarted", 
    "activateRadar", 
    "addRuntimeView", 
    "clearViewComponents", 
    "getControllerID", 
    "removeRuntimeView", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "updateRadarReadiness", 
    "updateRadarReadinessTime"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController", 
    "gui.battle_control.arena_info.interfaces.IRadarController", 
    "Event.EventsSubscriber"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__canActivate

- Kind: method
- Signature: (self, avatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__clearRadarData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__getRadarRadius

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__notifyRadarActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onRadarInfoReceived

- Kind: method
- Signature: (self, radarInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._calcActualTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._getRadarCooldownTotalTime

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._iterAllListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._launchReloadCallback

- Kind: method
- Signature: (self, actualTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actualTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._notifyRadarReloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._notifyTimeOutStarted

- Kind: method
- Signature: (self, actualTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actualTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.activateRadar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.addRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.removeRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.updateRadarReadiness

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReady"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.updateRadarReadinessTime

- Kind: method
- Signature: (self, radarReadinessTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarReadinessTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_CB_UPDATE_TICK_DELAY", 
    "_CB_UPDATE_TIMEOUT", 
    "_RadarReplayController__cancelUpdateCB", 
    "_RadarReplayController__currentTime", 
    "_RadarReplayController__ticksSinceLastUpdate", 
    "_RadarReplayController__updateCbId", 
    "_RadarReplayController__updateTimeOut", 
    "_launchReloadCallback", 
    "_notifyCoolDowntTime", 
    "_notifyTimeOutStarted", 
    "stopControl"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._RadarReplayController__cancelUpdateCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._RadarReplayController__updateTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._launchReloadCallback

- Kind: method
- Signature: (self, actualTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actualTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._notifyCoolDowntTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._notifyTimeOutStarted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.RadarResponseCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COOLDOWN", 
    "DESTROYED_VEHICLE", 
    "FAILURE", 
    "SUCCESS", 
    "WRONG_ARENA_PERIOD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.radar_ctrl._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.battle_control.controllers.radar_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.activateRadar (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.updateRadarReadiness (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController.updateRadarReadinessTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarController — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarActivated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarActivationFailed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarInfoReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.radarIsReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.reset (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.startTimeOut (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener.timeOutDone (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener.setCoolDownTimeSnapshot (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.IReplayRadarListener — INHERITS → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__cancelCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__clearRadarData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__getRadarRadius (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__notifyRadarActivated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onRadarInfoReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._RadarController__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._calcActualTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._getRadarCooldownTotalTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._iterAllListeners (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._launchReloadCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._notifyRadarReloaded (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController._notifyTimeOutStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.activateRadar (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.clearViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.updateRadarReadiness (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController.updateRadarReadinessTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — INHERITS → Event.EventsSubscriber (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — INHERITS → gui.battle_control.arena_info.interfaces.IRadarController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._RadarReplayController__cancelUpdateCB (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._RadarReplayController__updateTimeOut (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._launchReloadCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._notifyCoolDowntTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController._notifyTimeOutStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarReplayController — INHERITS → battle_royale.gui.battle_control.controllers.radar_ctrl.RadarController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.RadarResponseCode — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.radar_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.radar_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.radar_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.radar_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.radar_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.radar_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:03Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 101 relationships.
