# gui.battle_control.controllers.chat_cmd_ctrl runtime API

- Module: gui.battle_control.controllers.chat_cmd_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:08Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.chat_cmd_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "COMMAND_RESPONDING_MAPPING", 
    "CONTEXTCOMMAND", 
    "CONTEXTCOMMAND2", 
    "CTRL_MODE_NAME", 
    "ChatCommandsController", 
    "CommandMapping", 
    "DIRECT_ACTION_BATTLE_CHAT_COMMANDS", 
    "DefaultMarkerSubType", 
    "DestructibleEntity", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_GLOBAL_CMD_NAMES", 
    "EVENT_BUS_SCOPE", 
    "IBattleCommunicationsSettings", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ICommendationsController", 
    "ID_TO_BASENAME", 
    "INVALID_MARKER_SUBTYPE", 
    "KB_MAPPING", 
    "KeyboardShortcutLogger", 
    "LOCATION_CMD_NAMES", 
    "MarkerType", 
    "Math", 
    "MessengerEntry", 
    "ONE_SHOT_COMMANDS_TO_REPLIES", 
    "PROHIBITED_IF_DEAD", 
    "PROHIBITED_IF_SPECTATOR", 
    "PROTO_TYPE", 
    "ReplyState", 
    "TARGET_CMD_NAMES", 
    "TARGET_TYPE_TRANSLATION_MAPPING", 
    "Vehicle", 
    "_COMMAND_NAME_TRANSFORM_MARKER_TYPE", 
    "_logger", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getAimedAtPositionWithinBorders", 
    "getWorldRayAndPoint", 
    "isPlayerAvatar", 
    "logging", 
    "math", 
    "proto_getter", 
    "viewitems", 
    "weakref"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.chat_cmd_ctrl.CONTEXTCOMMAND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.chat_cmd_ctrl.CONTEXTCOMMAND2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.chat_cmd_ctrl.CTRL_MODE_NAME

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

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_ChatCommandsController__ammo", 
    "_ChatCommandsController__arenaDP", 
    "_ChatCommandsController__feedback", 
    "_ChatCommandsController__getAimedAtVehicleOrObject", 
    "_ChatCommandsController__getReloadTime", 
    "_ChatCommandsController__isEnabled", 
    "_ChatCommandsController__isProhibitedToSendIfDeadOrObserver", 
    "_ChatCommandsController__isSPG", 
    "_ChatCommandsController__isSPGAndInStrategicOrArtyMode", 
    "_ChatCommandsController__isTargetCorrect", 
    "_ChatCommandsController__markersManager", 
    "_ChatCommandsController__onBattleCommunicationChanged", 
    "_ChatCommandsController__onMarkersManagerMarkersCreated", 
    "_ChatCommandsController__sendChatCommand", 
    "_aimOffset", 
    "_uiPlayerSatisfactionRatingLogger", 
    "battleCommunications", 
    "commendationsCtrl", 
    "getAimedAtTargetData", 
    "getControllerID", 
    "getReplyStateForTargetIDAndMarkerType", 
    "handleChatCommand", 
    "handleContexChatCommand", 
    "isTargetAllyCommittedToMe", 
    "proto", 
    "sendAdvancedPositionPing", 
    "sendAttentionToObjective", 
    "sendAttentionToPosition3D", 
    "sendCancelReplyChatCommand", 
    "sendClearChatCommandsFromTarget", 
    "sendCommand", 
    "sendCommandToBase", 
    "sendEpicGlobalCommand", 
    "sendReloadingCommand", 
    "sendReplyChatCommand", 
    "sendTargetedCommand", 
    "sessionProvider", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getAimedAtVehicleOrObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getReloadTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isProhibitedToSendIfDeadOrObserver

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPG

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPGAndInStrategicOrArtyMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isTargetCorrect

- Kind: method
- Signature: (self, player, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onBattleCommunicationChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onMarkersManagerMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__sendChatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getAimedAtTargetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getReplyStateForTargetIDAndMarkerType

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "targetMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "action", 
      "targetID", 
      "isInRadialMenu"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.isTargetAllyCommittedToMe

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAdvancedPositionPing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "isInRadialMenu"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToObjective

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hqIdx", 
      "isAtk", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToPosition3D

- Kind: method
- Signature: (self, position, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCancelReplyChatCommand

- Kind: method
- Signature: (self, targetID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "targetMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommand

- Kind: method
- Signature: (self, cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommandToBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "baseIdx", 
      "cmdName", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendEpicGlobalCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmdName", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReloadingCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReplyChatCommand

- Kind: method
- Signature: (self, targetID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendTargetedCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmdName", 
      "targetID", 
      "isInRadialMenu"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.DefaultMarkerSubType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALLY_MARKER_SUBTYPE", 
    "ENEMY_MARKER_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleController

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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleController", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleController", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleController", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController.isCommendationsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController"
}

### gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController.isLiveTagsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController"
}

### gui.battle_control.controllers.chat_cmd_ctrl.INVALID_MARKER_SUBTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_sessionProvider", 
    "logKeyboardShortcutAction"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger.logKeyboardShortcutAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/player_satisfaction_rating/loggers.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.ReplyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAN_CANCEL_REPLY", 
    "CAN_CONFIRM", 
    "CAN_REPLY", 
    "CAN_RESPOND", 
    "NO_REPLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl._logger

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

### gui.battle_control.controllers.chat_cmd_ctrl.getAimedAtPositionWithinBorders

- Kind: function
- Signature: (aimOffsetX, aimOffsetY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "aimOffsetX", 
      "aimOffsetY"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.getWorldRayAndPoint

- Kind: function
- Signature: (x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "y"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.isPlayerAvatar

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

### gui.battle_control.controllers.chat_cmd_ctrl.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.battle_control.controllers.chat_cmd_ctrl.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.chat_cmd_ctrl.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.chat_cmd_ctrl.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getAimedAtVehicleOrObject (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isProhibitedToSendIfDeadOrObserver (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPG (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPGAndInStrategicOrArtyMode (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isTargetCorrect (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onBattleCommunicationChanged (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__sendChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getAimedAtTargetData (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.isTargetAllyCommittedToMe (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAdvancedPositionPing (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToObjective (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToPosition3D (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCancelReplyChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendClearChatCommandsFromTarget (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommandToBase (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendEpicGlobalCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReloadingCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReplyChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendTargetedCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.DefaultMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController — DECLARES_PROPERTY → gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger.logKeyboardShortcutAction (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.MarkerType — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.ReplyState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.proto_getter — DECLARES_METHOD → gui.battle_control.controllers.chat_cmd_ctrl.proto_getter.get (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → DestructibleEntity (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → Vehicle (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → math (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:08Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 110 relationships.
