# gui.battle_control.controllers.progress_circle_ctrl runtime API

- Module: gui.battle_control.controllers.progress_circle_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:31Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.progress_circle_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "EPIC_CONSTS", 
    "Event", 
    "IBattleController", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PROGRESS_CIRCLE_TYPE", 
    "ProgressTimerController", 
    "ProgressTimerPlugin", 
    "REPAIR_COMPLETE_BLOCKED_DELAY", 
    "REPAIR_POINT_ACTION", 
    "SECTOR_BASE_ACTION", 
    "SectorBasePlugin", 
    "StepRepairPlugin", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "partial", 
    "round", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.progress_circle_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.progress_circle_ctrl.EPIC_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.progress_circle_ctrl.IBattleController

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

### gui.battle_control.controllers.progress_circle_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.IBattleController", 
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

### gui.battle_control.controllers.progress_circle_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.IBattleController", 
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

### gui.battle_control.controllers.progress_circle_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.IBattleController", 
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

### gui.battle_control.controllers.progress_circle_ctrl.LOG_ERROR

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

### gui.battle_control.controllers.progress_circle_ctrl.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.PROGRESS_CIRCLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "RESUPPLY_CIRCLE", 
    "SECTOR_BASE_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getControllerID", 
    "getPlayerCircleState", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.getPlayerCircleState

- Kind: method
- Signature: (self, type_, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "type_", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_cooldownCallback", 
    "_getTime", 
    "_hideAll", 
    "_onPostMortemSwitched", 
    "_onRespawnVisibility", 
    "_onVehicleStateUpdated", 
    "_startCooldownCallback", 
    "_stopTimerCallback", 
    "fini", 
    "getPlayerState", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._cooldownCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._getTime

- Kind: method
- Signature: (self, nextTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._hideAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onRespawnVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "fromTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._startCooldownCallback

- Kind: method
- Signature: (self, idx, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._stopTimerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.getPlayerState

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.REPAIR_COMPLETE_BLOCKED_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.progress_circle_ctrl.REPAIR_POINT_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BECOME_DISABLED", 
    "BECOME_READY", 
    "CANCEL_REPAIR", 
    "COMPLETE_REPAIR", 
    "COOLDOWN", 
    "COOLDOWN_AFTER_COMPLETE", 
    "ENTER_WHILE_CD", 
    "ENTER_WHILE_FULL", 
    "LEAVE_WHILE_CD", 
    "REPAIR_STEP", 
    "RESTART_REPAIR", 
    "START_REPAIR"
  ], 
  "bases": []
}

### gui.battle_control.controllers.progress_circle_ctrl.SECTOR_BASE_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAPTURED", 
    "COOLDOWN", 
    "ENTER", 
    "ENTER_WHILE_CD", 
    "LEAVE", 
    "LEAVE_WHILE_CD", 
    "RESUME"
  ], 
  "bases": []
}

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SectorBasePlugin__stopBlockState", 
    "_action", 
    "_hideAll", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
  ]
}

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._SectorBasePlugin__stopBlockState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._action

- Kind: method
- Signature: (self, basePointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "basePointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._hideAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_StepRepairPlugin__delayedCooldown", 
    "_StepRepairPlugin__onSpectatorModeChanged", 
    "_action", 
    "_hideAll", 
    "_onRespawnVisibility", 
    "_stopTimerCallback", 
    "fini", 
    "getPlayerState", 
    "start"
  ], 
  "bases": [
    "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
  ]
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._StepRepairPlugin__delayedCooldown

- Kind: method
- Signature: (self, repairPointIndex, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._StepRepairPlugin__onSpectatorModeChanged

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._action

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime, percentageHealed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime", 
      "percentageHealed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._hideAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._onRespawnVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "fromTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._stopTimerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.getPlayerState

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/progress_circle_ctrl.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.VEHICLE_VIEW_STATE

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

### gui.battle_control.controllers.progress_circle_ctrl.partial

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

### gui.battle_control.controllers.progress_circle_ctrl.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "ndigits"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.progress_circle_ctrl.viewitems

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

### gui.battle_control.controllers.progress_circle_ctrl.viewvalues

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

- gui.battle_control.controllers.progress_circle_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.EPIC_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.PROGRESS_CIRCLE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.getPlayerCircleState (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._cooldownCallback (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._getTime (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._hideAll (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onPostMortemSwitched (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onRespawnVisibility (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._startCooldownCallback (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._stopTimerCallback (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.fini (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.getPlayerState (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.start (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._SectorBasePlugin__stopBlockState (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._action (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._hideAll (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin.fini (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin.start (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin — INHERITS → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._StepRepairPlugin__delayedCooldown (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._StepRepairPlugin__onSpectatorModeChanged (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._action (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._hideAll (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._onRespawnVisibility (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._stopTimerCallback (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.fini (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.getPlayerState (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — DECLARES_METHOD → gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.start (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin — INHERITS → gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.progress_circle_ctrl — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:31Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 44 relationships.
