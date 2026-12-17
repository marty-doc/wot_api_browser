# last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller runtime API

- Module: last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:10Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BigWorld", 
    "LSMarkerComponentNames", 
    "LSMarkersType", 
    "LSTeamChannelController", 
    "MESSENGER_ACTION_IDS", 
    "MESSENGER_COMMAND_TYPE", 
    "R", 
    "TeamChannelController", 
    "absolute_import", 
    "backport", 
    "g_settings", 
    "types", 
    "viewitems"
  ]
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.BATTLE_CHAT_COMMAND_NAMES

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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSMarkerComponentNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSMarkersType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BASE_RELATED_COMMANDS_NAME", 
    "_formatCommand"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
  ]
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController._formatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/messenger/gui/channel/bw_chat2/battle_channel_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS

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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS", 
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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS", 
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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS", 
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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS", 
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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS", 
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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS", 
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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS", 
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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS", 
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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_COMMAND_TYPE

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

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_broadcast", 
    "_formatCommand", 
    "filterMessage", 
    "isEnabled", 
    "sendCommand"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
  ]
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController._broadcast

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController._formatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.filterMessage

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.sendCommand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.viewitems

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

- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSMarkerComponentNames — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSMarkersType — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController._formatCommand (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController — INHERITS → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.adminChatCommandFromActionID (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.battleChatCommandFromActionID (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.getActionName (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isBattleChatAction (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isUnitChatAction (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.unitChatCommandFromActionID (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_COMMAND_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController._broadcast (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController._formatCommand (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.filterMessage (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.isEnabled (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController — DECLARES_METHOD → last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.sendCommand (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController — INHERITS → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:10Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 23 relationships.
