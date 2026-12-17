# frontline.gui.battle_control.controllers.base_respawn_ctrl runtime API

- Module: frontline.gui.battle_control.controllers.base_respawn_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:02Z
- Symbols: 128
- Resources: 0

## Runtime symbols

### frontline.gui.battle_control.controllers.base_respawn_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BaseRespawnsController", 
    "BattleCooldownManager", 
    "BigWorld", 
    "Event", 
    "IBattleSessionProvider", 
    "IRespawnView", 
    "IVehiclePostProgressionController", 
    "LOG_ERROR", 
    "REQUEST_COOLDOWN", 
    "ViewComponentsController", 
    "_RESPAWN_SOUND_ID", 
    "_RespawnInfo", 
    "_SWITCH_SETUPS_ACTION", 
    "_Vehicle", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "g_playerEvents", 
    "getSoundNotifications", 
    "namedtuple", 
    "unpackVehSetupsIndexes", 
    "vehicles"
  ]
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BATTLE_CTRL_ID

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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "_BaseRespawnsController__battleCtx", 
    "_BaseRespawnsController__battleSession", 
    "_BaseRespawnsController__clearRespawnSoundNotificationCallback", 
    "_BaseRespawnsController__cooldowns", 
    "_BaseRespawnsController__cooldownsManager", 
    "_BaseRespawnsController__eManager", 
    "_BaseRespawnsController__hide", 
    "_BaseRespawnsController__isShowUiAllowed", 
    "_BaseRespawnsController__isUIInited", 
    "_BaseRespawnsController__isUiShown", 
    "_BaseRespawnsController__limits", 
    "_BaseRespawnsController__onRoundFinished", 
    "_BaseRespawnsController__playerRespawnLives", 
    "_BaseRespawnsController__postProgressionCtrl", 
    "_BaseRespawnsController__refresh", 
    "_BaseRespawnsController__respawnInfo", 
    "_BaseRespawnsController__respawnSoundNotificationCallbackID", 
    "_BaseRespawnsController__respawnSoundNotificationRequest", 
    "_BaseRespawnsController__setRespawnSoundNotificationCallback", 
    "_BaseRespawnsController__setShowUiAllowed", 
    "_BaseRespawnsController__setupsIndexes", 
    "_BaseRespawnsController__startTimer", 
    "_BaseRespawnsController__stopTimer", 
    "_BaseRespawnsController__timerCallback", 
    "_BaseRespawnsController__triggerRespawnSoundNotification", 
    "_BaseRespawnsController__updateRespawnInfoExt", 
    "_BaseRespawnsController__vehicles", 
    "_show", 
    "chooseVehicleForRespawn", 
    "getControllerID", 
    "getLimits", 
    "isRespawnVisible", 
    "movingToRespawn", 
    "onPlayerRespawnLivesUpdated", 
    "onRespawnInfoUpdated", 
    "onRespawnVehiclesUpdated", 
    "onRespawnVisibilityChanged", 
    "onTeamRespawnLivesRestored", 
    "onVehicleDeployed", 
    "playerLives", 
    "respawnInfo", 
    "respawnPlayer", 
    "restoredTeamRespawnLives", 
    "sendSwitchVehSetupsLayout", 
    "setViewComponents", 
    "showUiAllowed", 
    "spawnVehicle", 
    "startControl", 
    "stopControl", 
    "switchVehSetupsLayout", 
    "updatePlayerRespawnLives", 
    "updateRespawnCooldowns", 
    "updateRespawnInfo", 
    "updateRespawnVehicles", 
    "updateVehicleLimits", 
    "vehicles"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__clearRespawnSoundNotificationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__onRoundFinished

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setRespawnSoundNotificationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setShowUiAllowed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__startTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__stopTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__triggerRespawnSoundNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__updateRespawnInfoExt

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.chooseVehicleForRespawn

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.isRespawnVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.movingToRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.playerLives

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.respawnInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.respawnPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.restoredTeamRespawnLives

- Kind: method
- Signature: (self, teams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.sendSwitchVehSetupsLayout

- Kind: method
- Signature: (self, vehCD, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehCD", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.showUiAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.spawnVehicle

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.switchVehSetupsLayout

- Kind: method
- Signature: (self, vehCD, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehCD", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updatePlayerRespawnLives

- Kind: method
- Signature: (self, respawnLives)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLives"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnCooldowns

- Kind: method
- Signature: (self, cooldowns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cooldowns"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnVehicles

- Kind: method
- Signature: (self, vehsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateVehicleLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_showSysMessage", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider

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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "hide", 
    "setBattleCtx", 
    "setLimits", 
    "setRespawnInfoExt", 
    "show", 
    "start", 
    "updateTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setRespawnInfoExt

- Kind: method
- Signature: (self, vehInfo, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInfo", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "selectedID", 
      "vehs", 
      "cooldowns", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.start

- Kind: method
- Signature: (self, vehs, isLimited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehs", 
      "isLimited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.updateTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "vehs", 
      "cooldowns", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.getInvalidProgressions

- Kind: method
- Signature: (self, diff, existingIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "existingIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isDisabledFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "settings", 
      "skipRentalIsOver"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isExistsFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.processVehExtData

- Kind: method
- Signature: (self, vehType, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController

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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController", 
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

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RESPAWN_SOUND_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_RespawnInfo(vehicleID, respawnTime, autoRespawnTime, respawnZones, chosenRespawnZone, vehSetupsIndexes)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoRespawnTime", 
    "chosenRespawnZone", 
    "respawnTime", 
    "respawnZones", 
    "vehSetupsIndexes", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _RespawnInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _RespawnInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.autoRespawnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.chosenRespawnZone

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.respawnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.respawnZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.vehSetupsIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._SWITCH_SETUPS_ACTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Vehicle(intCD, strCD, battleAbilities, crewDescrs, customRoleSlotTypeId, settings, vehPostProgression, vehSetups, vehSetupsIndexes, disabledSwitchGroupIDs)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battleAbilities", 
    "crewDescrs", 
    "customRoleSlotTypeId", 
    "disabledSwitchGroupIDs", 
    "intCD", 
    "settings", 
    "strCD", 
    "vehPostProgression", 
    "vehSetups", 
    "vehSetupsIndexes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Vehicle object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Vehicle object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.crewDescrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.disabledSwitchGroupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehPostProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehSetupsIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.defaultdict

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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.g_playerEvents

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

### frontline.gui.battle_control.controllers.base_respawn_ctrl.getSoundNotifications

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.base_respawn_ctrl.unpackVehSetupsIndexes

- Kind: function
- Signature: (vehSetupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehSetupsIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 168, 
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

- frontline.gui.battle_control.controllers.base_respawn_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__clearRespawnSoundNotificationCallback (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__hide (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__onRoundFinished (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__refresh (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setRespawnSoundNotificationCallback (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setShowUiAllowed (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__startTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__stopTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__triggerRespawnSoundNotification (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__updateRespawnInfoExt (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.chooseVehicleForRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.getControllerID (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.getLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.isRespawnVisible (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.movingToRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.respawnPlayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.restoredTeamRespawnLives (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.sendSwitchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.setViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.spawnVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.startControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.stopControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.switchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updatePlayerRespawnLives (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnCooldowns (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnVehicles (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateVehicleLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.playerLives (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.respawnInfo (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.showUiAllowed (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.vehicles (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager._showSysMessage (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager.lookupName (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.hide (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setBattleCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setRespawnInfoExt (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.updateTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._asdict (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._make (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._replace (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.autoRespawnTime (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.chosenRespawnZone (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.respawnTime (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.respawnZones (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.vehSetupsIndexes (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.vehicleID (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._asdict (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._make (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_METHOD → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._replace (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.battleAbilities (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.crewDescrs (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.customRoleSlotTypeId (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.disabledSwitchGroupIDs (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.intCD (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.settings (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.strCD (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehPostProgression (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehSetups (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehSetupsIndexes (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- frontline.gui.battle_control.controllers.base_respawn_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.base_respawn_ctrl — IMPORTS → Event (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.base_respawn_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.base_respawn_ctrl — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:02Z | runtime_introspection | Read-only REPL inventory: 128 symbols and 124 relationships.
