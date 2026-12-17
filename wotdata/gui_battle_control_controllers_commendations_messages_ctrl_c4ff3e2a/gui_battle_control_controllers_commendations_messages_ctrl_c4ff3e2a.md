# gui.battle_control.controllers.commendations_messages_ctrl runtime API

- Module: gui.battle_control.controllers.commendations_messages_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:08Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.commendations_messages_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "ClientActionMessage", 
    "CommendationHelpers", 
    "CommendationsMessagesController", 
    "CommendationsState", 
    "IBattleCommunicationsSettings", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ICommendationsController", 
    "MESSAGE_STATE_MARKER_MAP", 
    "MESSAGE_STATE_RESOURCE_MAP", 
    "MESSENGER_COMMAND_TYPE", 
    "R", 
    "_ACTIONS", 
    "_CommendationsActionMessage", 
    "_RECIPIENT_DURATION_MS", 
    "_SENDER_DURATION_MS", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_messengerEvents", 
    "logging", 
    "typing"
  ]
}

### gui.battle_control.controllers.commendations_messages_ctrl.ACTION_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.commendations_messages_ctrl.BATTLE_CHAT_COMMAND_NAMES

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

### gui.battle_control.controllers.commendations_messages_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.setMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CommendationsMessagesController__battleComSettings", 
    "_CommendationsMessagesController__commendationsCtrl", 
    "_CommendationsMessagesController__sessionProvider", 
    "_activateListeners", 
    "_addToChat", 
    "_canHandleCommand", 
    "_canShowFeedback", 
    "_deactivateListeners", 
    "_onCommandReceived", 
    "_onConfigChanged", 
    "getControllerID", 
    "sendCommendations", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._activateListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._addToChat

- Kind: method
- Signature: (self, targetID, resourceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "resourceName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._canHandleCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._canShowFeedback

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._deactivateListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._onCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.sendCommendations

- Kind: method
- Signature: (self, targetID, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._transitionStateOnReceive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._transitionStateOnSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.canSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.isReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.isSent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.transition

- Kind: method
- Signature: (self, isSender)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSender"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings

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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleController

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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleController", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleController", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleController", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController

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

### gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController.isCommendationsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController"
}

### gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController.isLiveTagsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController"
}

### gui.battle_control.controllers.commendations_messages_ctrl.MESSENGER_COMMAND_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getIconName"
  ], 
  "bases": [
    "messenger.proto.shared_messages.ClientActionMessage"
  ]
}

### gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.commendations_messages_ctrl._RECIPIENT_DURATION_MS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.commendations_messages_ctrl._SENDER_DURATION_MS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.commendations_messages_ctrl._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.commendations_messages_ctrl.ACTION_MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.getMessage (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.getType (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.setMessage (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._activateListeners (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._addToChat (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._canHandleCommand (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._canShowFeedback (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._deactivateListeners (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._onCommandReceived (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._onConfigChanged (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.sendCommendations (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.canSend (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.transition (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.isReceived (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.isSent (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController — DECLARES_PROPERTY → gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.MESSENGER_COMMAND_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.getActionName (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isBattleChatAction (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isUnitChatAction (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage — DECLARES_METHOD → gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage.getIconName (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage — INHERITS → messenger.proto.shared_messages.ClientActionMessage (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.commendations_messages_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl — IMPORTS → commendations_common.CommendationHelpers (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:08Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 98 relationships.
