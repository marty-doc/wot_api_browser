# gui.battle_control.controllers.team_bases_ctrl runtime API

- Module: gui.battle_control.controllers.team_bases_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:37Z
- Symbols: 109
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.team_bases_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BattleTeamsBasesController", 
    "BattleTeamsBasesPlayer", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "ITeamBasesListener", 
    "ITeamsBasesController", 
    "LOG_CURRENT_EXCEPTION", 
    "SoundGroups", 
    "TEAMS_IN_ARENA", 
    "ViewComponentsController", 
    "_AVAILABLE_TEAMS_NUMBERS", 
    "_BASE_CAPTURE_SOUND_NAME_ALLY", 
    "_BASE_CAPTURE_SOUND_NAME_ENEMY", 
    "_ENEMY_OFFSET_DISABLED_BY_GAMEPLAY", 
    "_UPDATE_POINTS_DELAY", 
    "absolute_import", 
    "createTeamsBasesCtrl", 
    "defaultdict", 
    "dependency", 
    "g_playerEvents", 
    "makeClientTeamBaseID", 
    "parseClientTeamBaseID", 
    "range", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.team_bases_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_BattleTeamsBasesController__addUpdateCallback", 
    "_BattleTeamsBasesController__arenaVisitor", 
    "_BattleTeamsBasesController__battleCtx", 
    "_BattleTeamsBasesController__callbackIDs", 
    "_BattleTeamsBasesController__captured", 
    "_BattleTeamsBasesController__clearUpdateCallback", 
    "_BattleTeamsBasesController__clearUpdateCallbacks", 
    "_BattleTeamsBasesController__clientIDs", 
    "_BattleTeamsBasesController__hasBaseID", 
    "_BattleTeamsBasesController__onRoundFinished", 
    "_BattleTeamsBasesController__onTeamChanged", 
    "_BattleTeamsBasesController__playCaptureSound", 
    "_BattleTeamsBasesController__points", 
    "_BattleTeamsBasesController__snap", 
    "_BattleTeamsBasesController__sounds", 
    "_BattleTeamsBasesController__stopCaptureSound", 
    "_BattleTeamsBasesController__stopCaptureSounds", 
    "_BattleTeamsBasesController__tickToUpdatePoints", 
    "_addCapturingTeamBase", 
    "_containsClientID", 
    "_getPoints", 
    "_getProgressRate", 
    "_getSnapDictForClientID", 
    "_removeBarEntry", 
    "_setSnapForClientID", 
    "_teamBaseLeft", 
    "_updatePoints", 
    "clearViewComponents", 
    "getControllerID", 
    "getTeamBasePoints", 
    "invalidateTeamBaseCaptured", 
    "invalidateTeamBasePoints", 
    "isTeamBaseCaptured", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.ITeamsBasesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__addUpdateCallback

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallback

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__hasBaseID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onRoundFinished

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__playCaptureSound

- Kind: method
- Signature: (self, playerTeam, baseTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerTeam", 
      "baseTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSound

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__tickToUpdatePoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam", 
      "points", 
      "timeLeft", 
      "invadersCnt", 
      "capturingStopped"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._containsClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getPoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getProgressRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getSnapDictForClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._removeBarEntry

- Kind: method
- Signature: (self, clientID, baseTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "baseTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._setSnapForClientID

- Kind: method
- Signature: (self, clientID, points, rate, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "clientID", 
      "points", 
      "rate", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._teamBaseLeft

- Kind: method
- Signature: (self, points, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "points", 
      "invadersCnt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._updatePoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.getTeamBasePoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBaseCaptured

- Kind: method
- Signature: (self, baseTeam, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseTeam", 
      "baseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBasePoints

- Kind: method
- Signature: (self, baseTeam, baseID, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "baseTeam", 
      "baseID", 
      "points", 
      "timeLeft", 
      "invadersCnt", 
      "capturingStopped"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.isTeamBaseCaptured

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getProgressRate"
  ], 
  "bases": [
    "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
  ]
}

### gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer._getProgressRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addCapturedTeamBase", 
    "addCapturingTeamBase", 
    "blockTeamBaseCapturing", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setNoBaseCapturing", 
    "setOffsetForEnemyPoints", 
    "setTeamBaseCaptured", 
    "stopTeamBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.addCapturedTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam", 
      "timeLeft", 
      "invadersCnt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam", 
      "points", 
      "rate", 
      "timeLeft", 
      "invadersCnt", 
      "capturingStopped"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.blockTeamBaseCapturing

- Kind: method
- Signature: (self, clientID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.removeTeamBase

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setNoBaseCapturing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setOffsetForEnemyPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setTeamBaseCaptured

- Kind: method
- Signature: (self, clientID, playerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.stopTeamBaseCapturing

- Kind: method
- Signature: (self, clientID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.updateTeamBasePoints

- Kind: method
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "clientID", 
      "points", 
      "rate", 
      "timeLeft", 
      "invadersCnt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidateTeamBaseCaptured", 
    "invalidateTeamBasePoints", 
    "removeTeamsBases"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.invalidateTeamBaseCaptured

- Kind: method
- Signature: (self, baseTeam, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseTeam", 
      "baseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.invalidateTeamBasePoints

- Kind: method
- Signature: (self, baseTeam, baseID, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "baseTeam", 
      "baseID", 
      "points", 
      "timeLeft", 
      "invadersCnt", 
      "capturingStopped"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.TEAMS_IN_ARENA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

### gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController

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

### gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController", 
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

### gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController", 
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

### gui.battle_control.controllers.team_bases_ctrl._AVAILABLE_TEAMS_NUMBERS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_step", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_len", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_stop", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_start", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "future.types.newrange.newrange"
}

### gui.battle_control.controllers.team_bases_ctrl._BASE_CAPTURE_SOUND_NAME_ALLY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.team_bases_ctrl._BASE_CAPTURE_SOUND_NAME_ENEMY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.team_bases_ctrl._UPDATE_POINTS_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.team_bases_ctrl.createTeamsBasesCtrl

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.defaultdict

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

### gui.battle_control.controllers.team_bases_ctrl.g_playerEvents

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

### gui.battle_control.controllers.team_bases_ctrl.makeClientTeamBaseID

- Kind: function
- Signature: (team, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "team", 
      "baseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.parseClientTeamBaseID

- Kind: function
- Signature: (clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.battle_control.controllers.team_bases_ctrl.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_bases_ctrl.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

### gui.battle_control.controllers.team_bases_ctrl.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

### gui.battle_control.controllers.team_bases_ctrl.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_bases_ctrl.range"
}

### gui.battle_control.controllers.team_bases_ctrl.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.team_bases_ctrl.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.team_bases_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__addUpdateCallback (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallback (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__hasBaseID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onRoundFinished (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onTeamChanged (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__playCaptureSound (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSound (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSounds (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__tickToUpdatePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._addCapturingTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._containsClientID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getPoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getProgressRate (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._getSnapDictForClientID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._removeBarEntry (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._setSnapForClientID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._teamBaseLeft (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController._updatePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.getTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.isTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — INHERITS → gui.battle_control.arena_info.interfaces.ITeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer._getProgressRate (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesPlayer — INHERITS → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.addCapturedTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.addCapturingTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.blockTeamBaseCapturing (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.removeTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setNoBaseCapturing (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setOffsetForEnemyPoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.setTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.stopTeamBaseCapturing (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener.updateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ITeamsBasesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.range.count (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.team_bases_ctrl.range.index (Runtime class dictionary)
- gui.battle_control.controllers.team_bases_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.range.start (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.range.step (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.team_bases_ctrl.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.team_bases_ctrl.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.team_bases_ctrl — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.team_bases_ctrl — EXPOSES_RUNTIME_INSTANCE → future.types.newrange.newrange (Instance found in module global namespace)
- gui.battle_control.controllers.team_bases_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.team_bases_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.team_bases_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.team_bases_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:37Z | runtime_introspection | Read-only REPL inventory: 109 symbols and 103 relationships.
