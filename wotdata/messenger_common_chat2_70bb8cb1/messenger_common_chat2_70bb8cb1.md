# messenger_common_chat2 runtime API

- Module: messenger_common_chat2
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:03Z
- Symbols: 112
- Resources: 0

## Runtime symbols

### messenger_common_chat2

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "ADMIN_CHAT_COMMANDS", 
    "ADMIN_CHAT_COMMANDS_BY_NAMES", 
    "AdminChatCommand", 
    "BATTLE_CHAT_COMMANDS", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CMD_COOLDOWN_ALLOWED_MARGIN", 
    "BattleChatCmdGameModeCoolDownData", 
    "BattleChatCommand", 
    "CHAT_COMMANDS_THAT_IGNORE_COOLDOWNS", 
    "CHAT_COMMAND_COOLDOWN_TYPE_IDS", 
    "COOLDOWN_SETTING_NAMES", 
    "ChatCommandBlockedData", 
    "DEFAULT_SPAM_PROTECTION_SETTING", 
    "EMPTY_ARGS", 
    "ExtBattleChatCommand", 
    "GENERIC_MESSENGER_ARGS", 
    "IS_CHINA", 
    "IS_CLIENT", 
    "MESSENGER_ACTION_IDS", 
    "MESSENGER_ERRORS", 
    "MESSENGER_LIMITS", 
    "MUC_SERVICE_TYPE", 
    "MUC_SERVICE_TYPES", 
    "RESPONSE_MESSENGER_ACTION_IDS", 
    "Template", 
    "UNIT_CHAT_COMMANDS", 
    "UNIT_CHAT_COMMANDS_BY_NAMES", 
    "UnitChatCommand", 
    "VOIP_CREDS_MODE_CHANNEL_REFRESH", 
    "VOIP_CREDS_MODE_DEFAULT", 
    "_ATTENTION_TO_COMMAND_COOLDOWN_DURATION", 
    "_COOLDOWN_OFFSET", 
    "_INITIAL_DEFAULT_BATTLE_CHAT_COOLDOWN_DURATION", 
    "_MAX_ATTENTION_TO_CHAT_COMMANDS_WITHIN_TIMEFRAME", 
    "_MAX_ATTENTION_TO_PER_TEAM", 
    "_MESSENGER_ACTION_NAMES", 
    "_MESSENGER_ERROR_NAMES", 
    "_OTHER_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_REACTIONAL_CHAT_CMD_COOLDOWN_DURATION", 
    "_SAME_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_SAME_PRIVATE_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_SAME_TARGET_PERSONAL_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_SHORT_BATTLE_CHAT_COOLDOWN_DURATION", 
    "_TEAM_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_TIMEFRAME_FOR_ATTENTION_TO_STORAGE", 
    "_g_id", 
    "_makeID", 
    "absolute_import", 
    "addBattleChatCommand", 
    "addCoolDowns", 
    "areSenderCooldownsActive", 
    "canResolveMucRoomsOfService", 
    "decimal_round", 
    "messageArgs", 
    "namedtuple", 
    "resolveMucRoomsOfService"
  ]
}

### messenger_common_chat2.AdminChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AdminChatCommand(id, name, timeout)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "name", 
    "timeout"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger_common_chat2.AdminChatCommand._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.AdminChatCommand", 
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

### messenger_common_chat2.AdminChatCommand._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AdminChatCommand object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.AdminChatCommand", 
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

### messenger_common_chat2.AdminChatCommand._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AdminChatCommand object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.AdminChatCommand", 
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

### messenger_common_chat2.AdminChatCommand.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

### messenger_common_chat2.AdminChatCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

### messenger_common_chat2.AdminChatCommand.timeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

### messenger_common_chat2.BATTLE_CHAT_COMMAND_NAMES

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

### messenger_common_chat2.BATTLE_CMD_COOLDOWN_ALLOWED_MARGIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleChatCmdGameModeCoolDownData(teamChatCmdCooldown, sameChatCmdCooldown, sameTargetChatCmdCooldown, otherChatCmdCooldown, attentionToTeamLimit, attentionToTimeframeLimit, timeframeToAttentionCmds)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attentionToTeamLimit", 
    "attentionToTimeframeLimit", 
    "otherChatCmdCooldown", 
    "sameChatCmdCooldown", 
    "sameTargetChatCmdCooldown", 
    "teamChatCmdCooldown", 
    "timeframeToAttentionCmds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData", 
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

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleChatCmdGameModeCoolDownData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData", 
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

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleChatCmdGameModeCoolDownData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData", 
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

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.attentionToTeamLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.attentionToTimeframeLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.otherChatCmdCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.sameChatCmdCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.sameTargetChatCmdCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.teamChatCmdCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.timeframeToAttentionCmds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger_common_chat2.BattleChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleChatCommand(id, name, cooldownPeriod, msgText, vehMarker, senderVehMarker, soundNotification, msgOnMarker, soundNotificationReply)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownPeriod", 
    "id", 
    "msgOnMarker", 
    "msgText", 
    "name", 
    "senderVehMarker", 
    "soundNotification", 
    "soundNotificationReply", 
    "vehMarker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger_common_chat2.BattleChatCommand._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.BattleChatCommand", 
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

### messenger_common_chat2.BattleChatCommand._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleChatCommand object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.BattleChatCommand", 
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

### messenger_common_chat2.BattleChatCommand._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleChatCommand object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.BattleChatCommand", 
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

### messenger_common_chat2.BattleChatCommand.cooldownPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.msgOnMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.msgText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.senderVehMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.soundNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.soundNotificationReply

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.vehMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.CHAT_COMMAND_COOLDOWN_TYPE_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ATTENTION_TO_BLOCKED_COOLDOWN", 
    "OTHER_COMMANDS_COOLDOWN", 
    "PRIVATE_COMMANDS_COOLDOWN", 
    "SAME_COMMAND_COOLDOWN", 
    "TIMEFRAME_DATA_COOLDOWN"
  ], 
  "bases": []
}

### messenger_common_chat2.ChatCommandBlockedData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ChatCommandBlockedData(reqID, cmdID, cooldownType, cooldownEnd, targetID)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cmdID", 
    "cooldownEnd", 
    "cooldownType", 
    "reqID", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger_common_chat2.ChatCommandBlockedData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData", 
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

### messenger_common_chat2.ChatCommandBlockedData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ChatCommandBlockedData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData", 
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

### messenger_common_chat2.ChatCommandBlockedData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ChatCommandBlockedData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData", 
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

### messenger_common_chat2.ChatCommandBlockedData.cmdID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

### messenger_common_chat2.ChatCommandBlockedData.cooldownEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

### messenger_common_chat2.ChatCommandBlockedData.cooldownType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

### messenger_common_chat2.ChatCommandBlockedData.reqID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

### messenger_common_chat2.ChatCommandBlockedData.targetID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

### messenger_common_chat2.DEFAULT_SPAM_PROTECTION_SETTING

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "teamChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "sameChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "sameTargetChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "otherChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "attentionToTeamLimit", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "attentionToTimeframeLimit", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "timeframeToAttentionCmds", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger_common_chat2.ExtBattleChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExtBattleChatCommand(name, markerType, cooldownPeriod, processorType, msgText, vehMarker, senderVehMarker, soundNotification, msgOnMarker, soundNotificationReply)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownPeriod", 
    "markerType", 
    "msgOnMarker", 
    "msgText", 
    "name", 
    "processorType", 
    "senderVehMarker", 
    "soundNotification", 
    "soundNotificationReply", 
    "vehMarker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger_common_chat2.ExtBattleChatCommand._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand", 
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

### messenger_common_chat2.ExtBattleChatCommand._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExtBattleChatCommand object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand", 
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

### messenger_common_chat2.ExtBattleChatCommand._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExtBattleChatCommand object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand", 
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

### messenger_common_chat2.ExtBattleChatCommand.cooldownPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.markerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.msgOnMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.msgText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.processorType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.senderVehMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.soundNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.soundNotificationReply

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.vehMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.GENERIC_MESSENGER_ARGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FLOAT_ARG_1", 
    "INT32_ARG_1", 
    "INT64_ARG_1", 
    "INT8_ARG_1", 
    "STR_ARG_1", 
    "STR_ARG_2", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### messenger_common_chat2.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger_common_chat2.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger_common_chat2.MESSENGER_ACTION_IDS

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

### messenger_common_chat2.MESSENGER_ACTION_IDS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS", 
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

### messenger_common_chat2.MESSENGER_ACTION_IDS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS", 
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

### messenger_common_chat2.MESSENGER_ACTION_IDS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS", 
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

### messenger_common_chat2.MESSENGER_ACTION_IDS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS", 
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

### messenger_common_chat2.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS", 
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

### messenger_common_chat2.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS", 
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

### messenger_common_chat2.MESSENGER_ACTION_IDS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS", 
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

### messenger_common_chat2.MESSENGER_ACTION_IDS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS", 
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

### messenger_common_chat2.MESSENGER_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CANNOT_BAN_ONESELF", 
    "COMMAND_IN_TEAM_COOLDOWN", 
    "CUSTOM_ERROR_ID", 
    "GENERIC_ERROR", 
    "IN_CHAT_BAN", 
    "IN_COOLDOWN", 
    "IS_BUSY", 
    "NOT_ALLOWED", 
    "NOT_READY", 
    "NO_ERROR", 
    "USER_NOT_FOUND", 
    "WRONG_ARGS", 
    "getErrorName"
  ], 
  "bases": []
}

### messenger_common_chat2.MESSENGER_ERRORS.getErrorName

- Kind: method
- Signature: (errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.MESSENGER_ERRORS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.MESSENGER_LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

### messenger_common_chat2.MUC_SERVICE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CLAN", 
    "STANDARD", 
    "USER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger_common_chat2.Template

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_invalid", 
    "delimiter", 
    "idpattern", 
    "pattern", 
    "safe_substitute", 
    "substitute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger_common_chat2.Template._invalid

- Kind: method
- Signature: (self, mo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.Template", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.Template.safe_substitute

- Kind: method
- Signature: (*args, **kws)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.Template", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger_common_chat2.Template.substitute

- Kind: method
- Signature: (*args, **kws)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.Template", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger_common_chat2.UnitChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UnitChatCommand(id, name, cooldownPeriod, msgText)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownPeriod", 
    "id", 
    "msgText", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger_common_chat2.UnitChatCommand._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.UnitChatCommand", 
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

### messenger_common_chat2.UnitChatCommand._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UnitChatCommand object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.UnitChatCommand", 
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

### messenger_common_chat2.UnitChatCommand._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UnitChatCommand object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger_common_chat2.UnitChatCommand", 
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

### messenger_common_chat2.UnitChatCommand.cooldownPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

### messenger_common_chat2.UnitChatCommand.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

### messenger_common_chat2.UnitChatCommand.msgText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

### messenger_common_chat2.UnitChatCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

### messenger_common_chat2.VOIP_CREDS_MODE_CHANNEL_REFRESH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger_common_chat2.VOIP_CREDS_MODE_DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger_common_chat2._ATTENTION_TO_COMMAND_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._COOLDOWN_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._INITIAL_DEFAULT_BATTLE_CHAT_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._MAX_ATTENTION_TO_CHAT_COMMANDS_WITHIN_TIMEFRAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger_common_chat2._MAX_ATTENTION_TO_PER_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger_common_chat2._OTHER_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._REACTIONAL_CHAT_CMD_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._SAME_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._SAME_PRIVATE_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._SAME_TARGET_PERSONAL_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._SHORT_BATTLE_CHAT_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._TEAM_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger_common_chat2._TIMEFRAME_FOR_ATTENTION_TO_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger_common_chat2._g_id

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger_common_chat2._makeID

- Kind: function
- Signature: (start=, range=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "start", 
      "range"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.addBattleChatCommand

- Kind: function
- Signature: (extCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "extCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 1268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.addCoolDowns

- Kind: function
- Signature: (currTime, listOfCoolDownTimeData, cmdID, cmdName, cmdCooldownTime, cmdTargetID, reqID, cooldownConf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "currTime", 
      "listOfCoolDownTimeData", 
      "cmdID", 
      "cmdName", 
      "cmdCooldownTime", 
      "cmdTargetID", 
      "reqID", 
      "cooldownConf"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 1420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.areSenderCooldownsActive

- Kind: function
- Signature: (currTime, listOfCoolDownTimeData, cmdIDToSend, targetIDToSend)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "currTime", 
      "listOfCoolDownTimeData", 
      "cmdIDToSend", 
      "targetIDToSend"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 1365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.canResolveMucRoomsOfService

- Kind: function
- Signature: (service)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "service"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "int32Arg1", 
      "int64Arg1", 
      "floatArg1", 
      "strArg1", 
      "strArg2", 
      "int8Arg1"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger_common_chat2.namedtuple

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

### messenger_common_chat2.resolveMucRoomsOfService

- Kind: function
- Signature: (service)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "service"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 1312, 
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

- messenger_common_chat2.AdminChatCommand — DECLARES_METHOD → messenger_common_chat2.AdminChatCommand._asdict (Runtime class dictionary)
- messenger_common_chat2.AdminChatCommand — DECLARES_METHOD → messenger_common_chat2.AdminChatCommand._make (Runtime class dictionary)
- messenger_common_chat2.AdminChatCommand — DECLARES_METHOD → messenger_common_chat2.AdminChatCommand._replace (Runtime class dictionary)
- messenger_common_chat2.AdminChatCommand — DECLARES_PROPERTY → messenger_common_chat2.AdminChatCommand.id (Runtime property descriptor)
- messenger_common_chat2.AdminChatCommand — DECLARES_PROPERTY → messenger_common_chat2.AdminChatCommand.name (Runtime property descriptor)
- messenger_common_chat2.AdminChatCommand — DECLARES_PROPERTY → messenger_common_chat2.AdminChatCommand.timeout (Runtime property descriptor)
- messenger_common_chat2.AdminChatCommand — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_METHOD → messenger_common_chat2.BattleChatCmdGameModeCoolDownData._asdict (Runtime class dictionary)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_METHOD → messenger_common_chat2.BattleChatCmdGameModeCoolDownData._make (Runtime class dictionary)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_METHOD → messenger_common_chat2.BattleChatCmdGameModeCoolDownData._replace (Runtime class dictionary)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCmdGameModeCoolDownData.attentionToTeamLimit (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCmdGameModeCoolDownData.attentionToTimeframeLimit (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCmdGameModeCoolDownData.otherChatCmdCooldown (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCmdGameModeCoolDownData.sameChatCmdCooldown (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCmdGameModeCoolDownData.sameTargetChatCmdCooldown (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCmdGameModeCoolDownData.teamChatCmdCooldown (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCmdGameModeCoolDownData.timeframeToAttentionCmds (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.BattleChatCommand — DECLARES_METHOD → messenger_common_chat2.BattleChatCommand._asdict (Runtime class dictionary)
- messenger_common_chat2.BattleChatCommand — DECLARES_METHOD → messenger_common_chat2.BattleChatCommand._make (Runtime class dictionary)
- messenger_common_chat2.BattleChatCommand — DECLARES_METHOD → messenger_common_chat2.BattleChatCommand._replace (Runtime class dictionary)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.cooldownPeriod (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.id (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.msgOnMarker (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.msgText (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.name (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.senderVehMarker (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.soundNotification (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.soundNotificationReply (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.BattleChatCommand.vehMarker (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.ChatCommandBlockedData — DECLARES_METHOD → messenger_common_chat2.ChatCommandBlockedData._asdict (Runtime class dictionary)
- messenger_common_chat2.ChatCommandBlockedData — DECLARES_METHOD → messenger_common_chat2.ChatCommandBlockedData._make (Runtime class dictionary)
- messenger_common_chat2.ChatCommandBlockedData — DECLARES_METHOD → messenger_common_chat2.ChatCommandBlockedData._replace (Runtime class dictionary)
- messenger_common_chat2.ChatCommandBlockedData — DECLARES_PROPERTY → messenger_common_chat2.ChatCommandBlockedData.cmdID (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData — DECLARES_PROPERTY → messenger_common_chat2.ChatCommandBlockedData.cooldownEnd (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData — DECLARES_PROPERTY → messenger_common_chat2.ChatCommandBlockedData.cooldownType (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData — DECLARES_PROPERTY → messenger_common_chat2.ChatCommandBlockedData.reqID (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData — DECLARES_PROPERTY → messenger_common_chat2.ChatCommandBlockedData.targetID (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_METHOD → messenger_common_chat2.ExtBattleChatCommand._asdict (Runtime class dictionary)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_METHOD → messenger_common_chat2.ExtBattleChatCommand._make (Runtime class dictionary)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_METHOD → messenger_common_chat2.ExtBattleChatCommand._replace (Runtime class dictionary)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.cooldownPeriod (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.markerType (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.msgOnMarker (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.msgText (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.name (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.processorType (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.senderVehMarker (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.soundNotification (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.soundNotificationReply (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — DECLARES_PROPERTY → messenger_common_chat2.ExtBattleChatCommand.vehMarker (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.GENERIC_MESSENGER_ARGS — INHERITS → enum.Enum (Runtime class __bases__)
- messenger_common_chat2.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ACTION_IDS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ACTION_IDS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ACTION_IDS.getActionName (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ACTION_IDS.isBattleChatAction (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ACTION_IDS.isUnitChatAction (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ACTION_IDS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ERRORS — DECLARES_METHOD → messenger_common_chat2.MESSENGER_ERRORS.getErrorName (Runtime class dictionary)
- messenger_common_chat2.MUC_SERVICE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger_common_chat2.Template — DECLARES_METHOD → messenger_common_chat2.Template._invalid (Runtime class dictionary)
- messenger_common_chat2.Template — DECLARES_METHOD → messenger_common_chat2.Template.safe_substitute (Runtime class dictionary)
- messenger_common_chat2.Template — DECLARES_METHOD → messenger_common_chat2.Template.substitute (Runtime class dictionary)
- messenger_common_chat2.Template — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger_common_chat2.UnitChatCommand — DECLARES_METHOD → messenger_common_chat2.UnitChatCommand._asdict (Runtime class dictionary)
- messenger_common_chat2.UnitChatCommand — DECLARES_METHOD → messenger_common_chat2.UnitChatCommand._make (Runtime class dictionary)
- messenger_common_chat2.UnitChatCommand — DECLARES_METHOD → messenger_common_chat2.UnitChatCommand._replace (Runtime class dictionary)
- messenger_common_chat2.UnitChatCommand — DECLARES_PROPERTY → messenger_common_chat2.UnitChatCommand.cooldownPeriod (Runtime property descriptor)
- messenger_common_chat2.UnitChatCommand — DECLARES_PROPERTY → messenger_common_chat2.UnitChatCommand.id (Runtime property descriptor)
- messenger_common_chat2.UnitChatCommand — DECLARES_PROPERTY → messenger_common_chat2.UnitChatCommand.msgText (Runtime property descriptor)
- messenger_common_chat2.UnitChatCommand — DECLARES_PROPERTY → messenger_common_chat2.UnitChatCommand.name (Runtime property descriptor)
- messenger_common_chat2.UnitChatCommand — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2 — EXPOSES_RUNTIME_INSTANCE → messenger_common_chat2.BattleChatCmdGameModeCoolDownData (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:03Z | runtime_introspection | Read-only REPL inventory: 112 symbols and 79 relationships.
