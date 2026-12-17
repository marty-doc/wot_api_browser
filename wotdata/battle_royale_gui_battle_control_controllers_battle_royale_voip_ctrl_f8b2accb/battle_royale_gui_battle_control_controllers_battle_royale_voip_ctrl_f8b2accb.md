# battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl runtime API

- Module: battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:58Z
- Symbols: 89
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_CTRL_ID", 
    "BRVOIPController", 
    "CommandMapping", 
    "IBRVOIPController", 
    "IBattleSessionProvider", 
    "IS_CHINA", 
    "ISettingsCore", 
    "SOUND", 
    "VOIP", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher", 
    "g_keyEventHandlers", 
    "getKey", 
    "logging", 
    "typing"
  ]
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BATTLE_CTRL_ID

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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BRVOIPController__VOIPManager", 
    "_BRVOIPController__handleKeyEvent", 
    "_BRVOIPController__isSoloPlayer", 
    "_BRVOIPController__onChannelAvailable", 
    "_BRVOIPController__restoreChannelState", 
    "_BRVOIPController__sessionProvider", 
    "_BRVOIPController__settingsCore", 
    "_BRVOIPController__subscribe", 
    "_BRVOIPController__tryActivateVOIP", 
    "_BRVOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IBRVOIPController"
  ]
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__VOIPManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__isSoloPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__onChannelAvailable

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__restoreChannelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__tryActivateVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.startControl

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isJoined", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore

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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl._logger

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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.getKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 192, 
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

- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__handleKeyEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__isSoloPlayer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__onChannelAvailable (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__restoreChannelState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__tryActivateVOIP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.toggleChannelConnection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__VOIPManager (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isJoined (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isVoipSupported (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController — INHERITS → gui.battle_control.arena_info.interfaces.IBRVOIPController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.toggleChannelConnection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isJoined (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isVoipSupported (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.fini (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.options (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.storages (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl — IMPORTS → VOIP (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl — IMPORTS → logging (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:58Z | runtime_introspection | Read-only REPL inventory: 89 symbols and 91 relationships.
