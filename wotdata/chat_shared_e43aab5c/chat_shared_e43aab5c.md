# chat_shared runtime API

- Module: chat_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:27Z
- Symbols: 182
- Resources: 0

## Runtime symbols

### chat_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 147, 
  "attribute_names": [
    "ActiveChannelsLimitReached", 
    "AddFriendError", 
    "AddIgnoredError", 
    "AttributeEnumItem", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BanCommandProcessor", 
    "BaseChatCommandProcessor", 
    "CHAT_ACTIONS", 
    "CHAT_CHANNEL_BATTLE", 
    "CHAT_CHANNEL_BATTLE_TEAM", 
    "CHAT_CHANNEL_CLAN", 
    "CHAT_CHANNEL_DESTROYING", 
    "CHAT_CHANNEL_NOTIFY_MEMBERS_COUNT", 
    "CHAT_CHANNEL_NOTIFY_MEMBERS_DELTA", 
    "CHAT_CHANNEL_NOTIFY_MEMBERS_IN_OUT", 
    "CHAT_CHANNEL_NOTIFY_MEMBERS_MASK", 
    "CHAT_CHANNEL_NOT_NOTIFY_MEMBERS_IN_OUT", 
    "CHAT_CHANNEL_PREBATTLE", 
    "CHAT_CHANNEL_PREBATTLE_CLAN", 
    "CHAT_CHANNEL_PRIVATE", 
    "CHAT_CHANNEL_SQUAD", 
    "CHAT_CHANNEL_TEAM", 
    "CHAT_CHANNEL_TOURNAMENT", 
    "CHAT_CHANNEL_TRAINING", 
    "CHAT_CHANNEL_UNIT", 
    "CHAT_CHANNEL_VOICE", 
    "CHAT_COMMANDS", 
    "CHAT_LOG", 
    "CHAT_MEMBER_BAN_TYPE", 
    "CHAT_MEMBER_GROUP", 
    "CHAT_MEMBER_ROLE", 
    "CHAT_MEMBER_STATUSES", 
    "CHAT_RESPONSES", 
    "CHAT_STATUS", 
    "ChannelEntityUnreachable", 
    "ChannelNotExists", 
    "ChatActionHandlers", 
    "ChatBannedError", 
    "ChatChannelKeyPrefix", 
    "ChatCommandError", 
    "ChatCommandInCooldown", 
    "ChatCommandNotAllowedError", 
    "ChatError", 
    "ChatException", 
    "ChatSQLError", 
    "CreatePrivateError", 
    "Enumeration", 
    "Event", 
    "IncorrectCharacter", 
    "IncorrectCommandArgumentError", 
    "InviteCommandError", 
    "InviteCreateError", 
    "InviteCreationNotAllowed", 
    "LOG_ERROR", 
    "MESSAGE_FILTER_TYPE", 
    "MapRemovalReason", 
    "MemberAlreadyBanned", 
    "MemberAlreadyModerator", 
    "MemberNotModerator", 
    "NOTIFICATION_GROUP", 
    "NoArgsCommandProcessor", 
    "OneStringArgCommandProcessor", 
    "RESTRICTION_TYPE", 
    "SM_REQUEST_INTERNAL_SYS_MESSAGES_FLAG", 
    "SM_REQUEST_PERSONAL_MESSAGES_FLAG", 
    "SM_REQUEST_SYSTEM_MESSAGES_FLAG", 
    "SYS_MESSAGE_IMPORTANCE", 
    "SYS_MESSAGE_TYPE", 
    "SetMutedError", 
    "SoftException", 
    "USERS_ROSTER_FRIEND", 
    "USERS_ROSTER_IGNORED", 
    "USERS_ROSTER_VOICE_MUTED", 
    "UnsetMutedError", 
    "UserBanCommandProcessor", 
    "UserBannedError", 
    "UserCommandProcessor", 
    "UserIgnoredError", 
    "UserNotExists", 
    "UserUnbanCommandProcessor", 
    "UsersRosterLimitReached", 
    "_checkRosterAccessBitmask", 
    "_g_chatCommandProcessors", 
    "_g_chatadmins", 
    "_testChannelFlag", 
    "_testFlags", 
    "absolute_import", 
    "basestring", 
    "boundActionResponseFilter", 
    "buildChannelsKey", 
    "buildChatActionData", 
    "compressSysMessage", 
    "constants", 
    "decompressSysMessage", 
    "g_chatCooldownData", 
    "getChannelsIDFromKey", 
    "getMembersListMode", 
    "getOperationCooldownPeriod", 
    "initChatCooldownData", 
    "isArenaBattleTeamFlags", 
    "isBattleChatCommand", 
    "isBattleChatCommandIdx", 
    "isBattleTeamFlags", 
    "isChannelChatCommand", 
    "isChannelChatCommandIdx", 
    "isChannelDestroying", 
    "isChannelDestroyingFlags", 
    "isChannelHasVoice", 
    "isChannelHasVoiceFlags", 
    "isChannelSecured", 
    "isChatAdmin", 
    "isClanChannel", 
    "isClanChannelFlags", 
    "isCommandMessage", 
    "isFromFriendRoster", 
    "isFromIgnoreRoster", 
    "isInviteCommand", 
    "isInviteCommandIdx", 
    "isMembersListSupported", 
    "isMembersListSupportedByFlags", 
    "isOperationInCooldown", 
    "isPermanentBan", 
    "isPrebattleChannel", 
    "isPrebattleChannelFlags", 
    "isPrebattleClanChannelFlags", 
    "isPrivateChannel", 
    "isRegularChannel", 
    "isRegularChannelFlags", 
    "isSkipBanCheckForChatCommand", 
    "isSkipBanCheckForCommandIdx", 
    "isSquadChannel", 
    "isTeamChannel", 
    "isTournamentChannelFlags", 
    "isTrainingChannel", 
    "isUserCommand", 
    "isUserCommandIdx", 
    "isVoiceMuted", 
    "long", 
    "noexcept", 
    "parseCommandMessage", 
    "pickle", 
    "setMembersListMode", 
    "time", 
    "verifyCommandData", 
    "wraps", 
    "zlib"
  ]
}

### chat_shared.ActiveChannelsLimitReached

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.ActiveChannelsLimitReached._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ActiveChannelsLimitReached", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.AddFriendError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.AddFriendError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.AddFriendError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.AddIgnoredError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.AddIgnoredError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.AddIgnoredError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.AttributeEnumItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AttributeEnumItem__data", 
    "get"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

### chat_shared.AttributeEnumItem.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.AttributeEnumItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "defval"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BATTLE_CHAT_COMMAND_NAMES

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

### chat_shared.BanCommandProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeTuple", 
    "verifyParsedData"
  ], 
  "bases": [
    "chat_shared.BaseChatCommandProcessor"
  ]
}

### chat_shared.BanCommandProcessor._makeTuple

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BanCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BanCommandProcessor.verifyParsedData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BanCommandProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "int64Arg", 
      "int16arg", 
      "stringArg1", 
      "stringArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BaseChatCommandProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BaseChatCommandProcessor__verifyRawData", 
    "_adjustTupleDataTypes", 
    "_command", 
    "_makeTuple", 
    "_verifyTupledData", 
    "parseRawData", 
    "set_command", 
    "verifyParsedData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### chat_shared.BaseChatCommandProcessor._BaseChatCommandProcessor__verifyRawData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BaseChatCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BaseChatCommandProcessor._adjustTupleDataTypes

- Kind: method
- Signature: (self, rawTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BaseChatCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawTuple"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BaseChatCommandProcessor._command

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

### chat_shared.BaseChatCommandProcessor._makeTuple

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BaseChatCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BaseChatCommandProcessor._verifyTupledData

- Kind: method
- Signature: (self, dataAsTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BaseChatCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataAsTuple"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BaseChatCommandProcessor.parseRawData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BaseChatCommandProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rawData", 
      "verifyData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BaseChatCommandProcessor.set_command

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BaseChatCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.BaseChatCommandProcessor.verifyParsedData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.BaseChatCommandProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "int64Arg", 
      "int16arg", 
      "stringArg1", 
      "stringArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.CHAT_CHANNEL_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_BATTLE_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_CLAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_DESTROYING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_NOTIFY_MEMBERS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_NOTIFY_MEMBERS_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_NOTIFY_MEMBERS_IN_OUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_NOTIFY_MEMBERS_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_NOT_NOTIFY_MEMBERS_IN_OUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_PREBATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_PREBATTLE_CLAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_PRIVATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_SQUAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_TOURNAMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_TRAINING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_UNIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_CHANNEL_VOICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.CHAT_LOG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIONS", 
    "MESSAGES", 
    "NONE"
  ], 
  "bases": []
}

### chat_shared.CHAT_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NONE_OR_DESTROYED", 
    "OK", 
    "ORIGIN_DISCONNECTED"
  ], 
  "bases": []
}

### chat_shared.ChannelEntityUnreachable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatException"
  ]
}

### chat_shared.ChannelEntityUnreachable._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChannelEntityUnreachable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChannelNotExists

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatException"
  ]
}

### chat_shared.ChannelNotExists._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChannelNotExists", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatActionHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clear", 
    "_getActionHandlers", 
    "_onEntityDestroy", 
    "_onEntityInit", 
    "_onEntityRestore", 
    "_subscribeActionHandler", 
    "_unsubscribeActionHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### chat_shared.ChatActionHandlers._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatActionHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatActionHandlers._getActionHandlers

- Kind: method
- Signature: (self, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatActionHandlers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatActionHandlers._onEntityDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatActionHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatActionHandlers._onEntityInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatActionHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatActionHandlers._onEntityRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatActionHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatActionHandlers._subscribeActionHandler

- Kind: method
- Signature: (self, actionId, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatActionHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionId", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatActionHandlers._unsubscribeActionHandler

- Kind: method
- Signature: (self, actionId, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatActionHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionId", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatBannedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.ChatBannedError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatBannedError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatChannelKeyPrefix

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### chat_shared.ChatCommandError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.ChatCommandError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatCommandError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatCommandInCooldown

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

### chat_shared.ChatCommandNotAllowedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

### chat_shared.ChatError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ChatError__get_message", 
    "_getMessage", 
    "message", 
    "messageArgs", 
    "response"
  ], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### chat_shared.ChatError._ChatError__get_message

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.ChatError.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "chat_shared.ChatError"
}

### chat_shared.ChatError.messageArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "chat_shared.ChatError"
}

### chat_shared.ChatError.response

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "chat_shared.ChatError"
}

### chat_shared.ChatException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.ChatSQLError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.ChatSQLError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.ChatSQLError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.CreatePrivateError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.CreatePrivateError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.CreatePrivateError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.Enumeration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<member '__doc__' of 'Enumeration' objects>

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### chat_shared.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "enumItem", 
      "instance", 
      "uniqueNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.Event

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

### chat_shared.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.Event", 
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

### chat_shared.IncorrectCharacter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.IncorrectCharacter._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.IncorrectCharacter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.IncorrectCommandArgumentError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

### chat_shared.InviteCommandError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.InviteCommandError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.InviteCommandError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.InviteCreateError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.InviteCommandError"
  ]
}

### chat_shared.InviteCreationNotAllowed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.InviteCreateError"
  ]
}

### chat_shared.LOG_ERROR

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

### chat_shared.MESSAGE_FILTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EXCLUDE", 
    "INCLUDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### chat_shared.MapRemovalReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MAP_DISABLED", 
    "SLOT_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### chat_shared.MemberAlreadyBanned

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

### chat_shared.MemberAlreadyModerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

### chat_shared.MemberNotModerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

### chat_shared.NoArgsCommandProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.BaseChatCommandProcessor"
  ]
}

### chat_shared.OneStringArgCommandProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeTuple"
  ], 
  "bases": [
    "chat_shared.BaseChatCommandProcessor"
  ]
}

### chat_shared.OneStringArgCommandProcessor._makeTuple

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.OneStringArgCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.RESTRICTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA_BAN", 
    "BAN", 
    "CHAT_BAN", 
    "CLAN", 
    "MINORS_RESTRICTION", 
    "NONE", 
    "RANGE"
  ], 
  "bases": []
}

### chat_shared.SM_REQUEST_INTERNAL_SYS_MESSAGES_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.SM_REQUEST_PERSONAL_MESSAGES_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.SM_REQUEST_SYSTEM_MESSAGES_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.SetMutedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.SetMutedError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.SetMutedError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### chat_shared.USERS_ROSTER_FRIEND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.USERS_ROSTER_IGNORED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.USERS_ROSTER_VOICE_MUTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### chat_shared.UnsetMutedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.UnsetMutedError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UnsetMutedError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.UserBanCommandProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_UserBanCommandProcessor__BAN_TIME_RE", 
    "_makeTuple", 
    "re", 
    "verifyParsedData"
  ], 
  "bases": [
    "chat_shared.UserCommandProcessor"
  ]
}

### chat_shared.UserBanCommandProcessor._makeTuple

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UserBanCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.UserBanCommandProcessor.verifyParsedData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UserBanCommandProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "int64Arg", 
      "int16arg", 
      "stringArg1", 
      "stringArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.UserBannedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.UserBannedError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UserBannedError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.UserCommandProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_USER_BAN_TYPES"
  ], 
  "bases": [
    "chat_shared.BaseChatCommandProcessor"
  ]
}

### chat_shared.UserIgnoredError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.UserIgnoredError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UserIgnoredError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.UserNotExists

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatException"
  ]
}

### chat_shared.UserNotExists._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UserNotExists", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.UserUnbanCommandProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeTuple", 
    "verifyParsedData"
  ], 
  "bases": [
    "chat_shared.UserCommandProcessor"
  ]
}

### chat_shared.UserUnbanCommandProcessor._makeTuple

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UserUnbanCommandProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.UserUnbanCommandProcessor.verifyParsedData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UserUnbanCommandProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "int64Arg", 
      "int16arg", 
      "stringArg1", 
      "stringArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.UsersRosterLimitReached

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### chat_shared.UsersRosterLimitReached._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "chat_shared.UsersRosterLimitReached", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared._checkRosterAccessBitmask

- Kind: function
- Signature: (rosterData, bitmask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rosterData", 
      "bitmask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared._testChannelFlag

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "channelInfo", 
      "testedFlag", 
      "resultForNone"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared._testFlags

- Kind: function
- Signature: (flags, testedFlag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "flags", 
      "testedFlag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### chat_shared.boundActionResponseFilter

- Kind: function
- Signature: (response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "response"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.buildChannelsKey

- Kind: function
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.buildChatActionData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "action", 
      "channelId"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### chat_shared.compressSysMessage

- Kind: function
- Signature: (message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 2034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.decompressSysMessage

- Kind: function
- Signature: (message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 2046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.getChannelsIDFromKey

- Kind: function
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### chat_shared.getMembersListMode

- Kind: function
- Signature: (channelNotifyFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelNotifyFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.getOperationCooldownPeriod

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "operation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.initChatCooldownData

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
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isArenaBattleTeamFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isBattleChatCommand

- Kind: function
- Signature: (cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isBattleChatCommandIdx

- Kind: function
- Signature: (cmdIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isBattleTeamFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isChannelChatCommand

- Kind: function
- Signature: (cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isChannelChatCommandIdx

- Kind: function
- Signature: (cmdIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isChannelDestroying

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isChannelDestroyingFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isChannelHasVoice

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isChannelHasVoiceFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isChannelSecured

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isChatAdmin

- Kind: function
- Signature: (username)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "username"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isClanChannel

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isClanChannelFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isCommandMessage

- Kind: function
- Signature: (message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isFromFriendRoster

- Kind: function
- Signature: (rosterData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rosterData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 2003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isFromIgnoreRoster

- Kind: function
- Signature: (rosterData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rosterData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isInviteCommand

- Kind: function
- Signature: (cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isInviteCommandIdx

- Kind: function
- Signature: (cmdIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isMembersListSupported

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isMembersListSupportedByFlags

- Kind: function
- Signature: (channelNotifyFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelNotifyFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1981, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isOperationInCooldown

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cooldownData", 
      "operation", 
      "update"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isPermanentBan

- Kind: function
- Signature: (banTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "banTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isPrebattleChannel

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isPrebattleChannelFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isPrebattleClanChannelFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isPrivateChannel

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isRegularChannel

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isRegularChannelFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isSkipBanCheckForChatCommand

- Kind: function
- Signature: (cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isSkipBanCheckForCommandIdx

- Kind: function
- Signature: (cmdIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isSquadChannel

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isTeamChannel

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isTournamentChannelFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isTrainingChannel

- Kind: function
- Signature: (channelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isUserCommand

- Kind: function
- Signature: (cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isUserCommandIdx

- Kind: function
- Signature: (cmdIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmdIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.isVoiceMuted

- Kind: function
- Signature: (rosterData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rosterData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 2011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### chat_shared.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.parseCommandMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "verifyArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.setMembersListMode

- Kind: function
- Signature: (channelNotifyFlags, newMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "channelNotifyFlags", 
      "newMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.verifyCommandData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "command", 
      "int64Arg", 
      "int16arg", 
      "stringArg1", 
      "stringArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/common/chat_shared.py", 
    "first_line": 1478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### chat_shared.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- chat_shared.ActiveChannelsLimitReached — DECLARES_METHOD → chat_shared.ActiveChannelsLimitReached._getMessage (Runtime class dictionary)
- chat_shared.ActiveChannelsLimitReached — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.AddFriendError — DECLARES_METHOD → chat_shared.AddFriendError._getMessage (Runtime class dictionary)
- chat_shared.AddFriendError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.AddIgnoredError — DECLARES_METHOD → chat_shared.AddIgnoredError._getMessage (Runtime class dictionary)
- chat_shared.AddIgnoredError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.AttributeEnumItem — DECLARES_METHOD → chat_shared.AttributeEnumItem.get (Runtime class dictionary)
- chat_shared.AttributeEnumItem — INHERITS → enumerations.EnumItem (Runtime class __bases__)
- chat_shared.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- chat_shared.BanCommandProcessor — DECLARES_METHOD → chat_shared.BanCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared.BanCommandProcessor — DECLARES_METHOD → chat_shared.BanCommandProcessor.verifyParsedData (Runtime class dictionary)
- chat_shared.BanCommandProcessor — INHERITS → chat_shared.BaseChatCommandProcessor (Runtime class __bases__)
- chat_shared.BaseChatCommandProcessor — DECLARES_METHOD → chat_shared.BaseChatCommandProcessor._BaseChatCommandProcessor__verifyRawData (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor — DECLARES_METHOD → chat_shared.BaseChatCommandProcessor._adjustTupleDataTypes (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor — DECLARES_METHOD → chat_shared.BaseChatCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor — DECLARES_METHOD → chat_shared.BaseChatCommandProcessor._verifyTupledData (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor — DECLARES_METHOD → chat_shared.BaseChatCommandProcessor.parseRawData (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor — DECLARES_METHOD → chat_shared.BaseChatCommandProcessor.set_command (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor — DECLARES_METHOD → chat_shared.BaseChatCommandProcessor.verifyParsedData (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor — DECLARES_PROPERTY → chat_shared.BaseChatCommandProcessor._command (Runtime property descriptor)
- chat_shared.BaseChatCommandProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- chat_shared.ChannelEntityUnreachable — DECLARES_METHOD → chat_shared.ChannelEntityUnreachable._getMessage (Runtime class dictionary)
- chat_shared.ChannelEntityUnreachable — INHERITS → chat_shared.ChatException (Runtime class __bases__)
- chat_shared.ChannelNotExists — DECLARES_METHOD → chat_shared.ChannelNotExists._getMessage (Runtime class dictionary)
- chat_shared.ChannelNotExists — INHERITS → chat_shared.ChatException (Runtime class __bases__)
- chat_shared.ChatActionHandlers — DECLARES_METHOD → chat_shared.ChatActionHandlers._clear (Runtime class dictionary)
- chat_shared.ChatActionHandlers — DECLARES_METHOD → chat_shared.ChatActionHandlers._getActionHandlers (Runtime class dictionary)
- chat_shared.ChatActionHandlers — DECLARES_METHOD → chat_shared.ChatActionHandlers._onEntityDestroy (Runtime class dictionary)
- chat_shared.ChatActionHandlers — DECLARES_METHOD → chat_shared.ChatActionHandlers._onEntityInit (Runtime class dictionary)
- chat_shared.ChatActionHandlers — DECLARES_METHOD → chat_shared.ChatActionHandlers._onEntityRestore (Runtime class dictionary)
- chat_shared.ChatActionHandlers — DECLARES_METHOD → chat_shared.ChatActionHandlers._subscribeActionHandler (Runtime class dictionary)
- chat_shared.ChatActionHandlers — DECLARES_METHOD → chat_shared.ChatActionHandlers._unsubscribeActionHandler (Runtime class dictionary)
- chat_shared.ChatActionHandlers — INHERITS → __builtin__.object (Runtime class __bases__)
- chat_shared.ChatBannedError — DECLARES_METHOD → chat_shared.ChatBannedError._getMessage (Runtime class dictionary)
- chat_shared.ChatBannedError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.ChatCommandError — DECLARES_METHOD → chat_shared.ChatCommandError._getMessage (Runtime class dictionary)
- chat_shared.ChatCommandError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.ChatCommandInCooldown — INHERITS → chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.ChatCommandNotAllowedError — INHERITS → chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.ChatError — DECLARES_METHOD → chat_shared.ChatError._ChatError__get_message (Runtime class dictionary)
- chat_shared.ChatError — DECLARES_METHOD → chat_shared.ChatError._getMessage (Runtime class dictionary)
- chat_shared.ChatError — DECLARES_PROPERTY → chat_shared.ChatError.message (Runtime property descriptor)
- chat_shared.ChatError — DECLARES_PROPERTY → chat_shared.ChatError.messageArgs (Runtime property descriptor)
- chat_shared.ChatError — DECLARES_PROPERTY → chat_shared.ChatError.response (Runtime property descriptor)
- chat_shared.ChatError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- chat_shared.ChatException — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.ChatSQLError — DECLARES_METHOD → chat_shared.ChatSQLError._getMessage (Runtime class dictionary)
- chat_shared.ChatSQLError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.CreatePrivateError — DECLARES_METHOD → chat_shared.CreatePrivateError._getMessage (Runtime class dictionary)
- chat_shared.CreatePrivateError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.Enumeration — DECLARES_METHOD → chat_shared.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- chat_shared.Enumeration — DECLARES_METHOD → chat_shared.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- chat_shared.Enumeration — DECLARES_METHOD → chat_shared.Enumeration.all (Runtime class dictionary)
- chat_shared.Enumeration — DECLARES_METHOD → chat_shared.Enumeration.inject (Runtime class dictionary)
- chat_shared.Enumeration — DECLARES_METHOD → chat_shared.Enumeration.keys (Runtime class dictionary)
- chat_shared.Enumeration — DECLARES_METHOD → chat_shared.Enumeration.lookup (Runtime class dictionary)
- chat_shared.Enumeration — DECLARES_METHOD → chat_shared.Enumeration.of (Runtime class dictionary)
- chat_shared.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)
- chat_shared.Event — DECLARES_METHOD → chat_shared.Event.clear (Runtime class dictionary)
- chat_shared.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- chat_shared.IncorrectCharacter — DECLARES_METHOD → chat_shared.IncorrectCharacter._getMessage (Runtime class dictionary)
- chat_shared.IncorrectCharacter — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.IncorrectCommandArgumentError — INHERITS → chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.InviteCommandError — DECLARES_METHOD → chat_shared.InviteCommandError._getMessage (Runtime class dictionary)
- chat_shared.InviteCommandError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.InviteCreateError — INHERITS → chat_shared.InviteCommandError (Runtime class __bases__)
- chat_shared.InviteCreationNotAllowed — INHERITS → chat_shared.InviteCreateError (Runtime class __bases__)
- chat_shared.MESSAGE_FILTER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- chat_shared.MapRemovalReason — INHERITS → __builtin__.object (Runtime class __bases__)
- chat_shared.MemberAlreadyBanned — INHERITS → chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.MemberAlreadyModerator — INHERITS → chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.MemberNotModerator — INHERITS → chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.NoArgsCommandProcessor — INHERITS → chat_shared.BaseChatCommandProcessor (Runtime class __bases__)
- chat_shared.OneStringArgCommandProcessor — DECLARES_METHOD → chat_shared.OneStringArgCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared.OneStringArgCommandProcessor — INHERITS → chat_shared.BaseChatCommandProcessor (Runtime class __bases__)
- chat_shared.SetMutedError — DECLARES_METHOD → chat_shared.SetMutedError._getMessage (Runtime class dictionary)
- chat_shared.SetMutedError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- chat_shared.UnsetMutedError — DECLARES_METHOD → chat_shared.UnsetMutedError._getMessage (Runtime class dictionary)
- chat_shared.UnsetMutedError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.UserBanCommandProcessor — DECLARES_METHOD → chat_shared.UserBanCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared.UserBanCommandProcessor — DECLARES_METHOD → chat_shared.UserBanCommandProcessor.verifyParsedData (Runtime class dictionary)
- chat_shared.UserBanCommandProcessor — INHERITS → chat_shared.UserCommandProcessor (Runtime class __bases__)
- chat_shared.UserBannedError — DECLARES_METHOD → chat_shared.UserBannedError._getMessage (Runtime class dictionary)
- chat_shared.UserBannedError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.UserCommandProcessor — INHERITS → chat_shared.BaseChatCommandProcessor (Runtime class __bases__)
- chat_shared.UserIgnoredError — DECLARES_METHOD → chat_shared.UserIgnoredError._getMessage (Runtime class dictionary)
- chat_shared.UserIgnoredError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.UserNotExists — DECLARES_METHOD → chat_shared.UserNotExists._getMessage (Runtime class dictionary)
- chat_shared.UserNotExists — INHERITS → chat_shared.ChatException (Runtime class __bases__)
- chat_shared.UserUnbanCommandProcessor — DECLARES_METHOD → chat_shared.UserUnbanCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared.UserUnbanCommandProcessor — DECLARES_METHOD → chat_shared.UserUnbanCommandProcessor.verifyParsedData (Runtime class dictionary)
- chat_shared.UserUnbanCommandProcessor — INHERITS → chat_shared.UserCommandProcessor (Runtime class __bases__)
- chat_shared.UsersRosterLimitReached — DECLARES_METHOD → chat_shared.UsersRosterLimitReached._getMessage (Runtime class dictionary)
- chat_shared.UsersRosterLimitReached — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- chat_shared.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- chat_shared.long — INHERITS → __builtin__.object (Runtime class __bases__)
- chat_shared — IMPORTS → constants (Runtime module namespace reference)
- chat_shared — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- chat_shared — IMPORTS → time (Runtime module namespace reference)
- chat_shared — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:27Z | runtime_introspection | Read-only REPL inventory: 182 symbols and 101 relationships.
