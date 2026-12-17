# ClientChat runtime API

- Module: ClientChat
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:44Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### ClientChat

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_ACTIONS", 
    "CHAT_COMMANDS", 
    "CHAT_RESPONSES", 
    "ChatCommandError", 
    "ChatCommandInCooldown", 
    "ChatError", 
    "ClientChat", 
    "Event", 
    "INVITE_TYPES", 
    "IS_CLIENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SYS_MESSAGE_TYPE", 
    "SequenceIDGenerator", 
    "USER_SEARCH_MODE", 
    "absolute_import", 
    "buildChatActionData", 
    "chat_shared", 
    "deque", 
    "isCommandMessage", 
    "parseCommandMessage", 
    "pickle", 
    "time", 
    "tm", 
    "zlib"
  ]
}

### ClientChat.ChatCommandError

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

### ClientChat.ChatCommandError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ChatCommandError", 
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

### ClientChat.ChatCommandInCooldown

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

### ClientChat.ChatError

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

### ClientChat.ChatError._ChatError__get_message

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ChatError", 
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

### ClientChat.ChatError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ChatError", 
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

### ClientChat.ChatError.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

### ClientChat.ChatError.messageArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

### ClientChat.ChatError.response

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

### ClientChat.ClientChat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "_ClientChat__actionHandlers", 
    "_ClientChat__baseChannelChatCommand", 
    "_ClientChat__baseChatCommand", 
    "_ClientChat__baseInviteCommand", 
    "_ClientChat__dataProcessors", 
    "_ClientChat__dataTimeProcessor", 
    "_ClientChat__getChatActionCallbacks", 
    "_ClientChat__inviteDataTimeProcessor", 
    "_ClientChat__onReceiveInvite", 
    "_ClientChat__receiveStreamedData", 
    "_ClientChat__systemMessageTimeProcessor", 
    "_processChatError", 
    "acceptPrebattleInvite", 
    "acquireRequestID", 
    "addFriend", 
    "addIgnored", 
    "broadcast", 
    "createBarterInvite", 
    "createChatChannel", 
    "createPrebattleInvite", 
    "createPrivate", 
    "destroyChatChannel", 
    "enterChat", 
    "findChatChannels", 
    "findUsers", 
    "getActiveInvites", 
    "getArchiveInvites", 
    "getChannelInfoById", 
    "leaveChat", 
    "logVivoxLogin", 
    "onChatAction", 
    "onChatActionFailure", 
    "rejectInvite", 
    "removeFriend", 
    "removeIgnored", 
    "requestChatChannelMembers", 
    "requestChatChannelMembersCount", 
    "requestFriendStatus", 
    "requestLastSysMessages", 
    "requestSystemChatChannels", 
    "requestUsersRoster", 
    "requestVOIPCredentials", 
    "sendChannelChatCommand", 
    "setChatActionsCallbacks", 
    "subscribeChatAction", 
    "unsubscribeChatAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientChat.ClientChat._ClientChat__baseChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "channelID", 
      "command", 
      "int64Arg", 
      "int16Arg", 
      "stringArg1", 
      "stringArg2", 
      "ignoreCooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._ClientChat__baseChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "command", 
      "channelID", 
      "int64Arg", 
      "int16Arg", 
      "stringArg1", 
      "stringArg2", 
      "ignoreCooldown", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "", 
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._ClientChat__baseInviteCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "command", 
      "inviteType", 
      "receiverName", 
      "int64Arg", 
      "int16Arg", 
      "stringArg1", 
      "stringArg2", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0", 
      "0", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._ClientChat__dataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._ClientChat__getChatActionCallbacks

- Kind: method
- Signature: (self, action, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._ClientChat__inviteDataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._ClientChat__onReceiveInvite

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatActionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._ClientChat__receiveStreamedData

- Kind: method
- Signature: (self, streamID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "streamID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._ClientChat__systemMessageTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat._processChatError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "action", 
      "channelId", 
      "chatError", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.acceptPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inviteID", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.acquireRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.addFriend

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "friendID", 
      "friendName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.addIgnored

- Kind: method
- Signature: (self, ignoredID, ignoredName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ignoredID", 
      "ignoredName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.broadcast

- Kind: method
- Signature: (self, channelId, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelId", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.createBarterInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "receiverName", 
      "auxText", 
      "itemID", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.createChatChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelName", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.createPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "receiverName", 
      "auxText", 
      "prebattleID", 
      "prebattleType", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.createPrivate

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "friendID", 
      "friendName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.destroyChatChannel

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.enterChat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelId", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.findChatChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sample", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.findUsers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userNamePattern", 
      "onlineMode", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.getActiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.getArchiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.getChannelInfoById

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.leaveChat

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.onChatAction

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatActionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.onChatActionFailure

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.rejectInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inviteID", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.removeFriend

- Kind: method
- Signature: (self, friendID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "friendID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.removeIgnored

- Kind: method
- Signature: (self, ignoredID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoredID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.requestChatChannelMembers

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.requestChatChannelMembersCount

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.requestFriendStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "friendID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.requestLastSysMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.requestSystemChatChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.requestUsersRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.requestVOIPCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changePwd"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.sendChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "channelID", 
      "command", 
      "int64Arg", 
      "int16Arg", 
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
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.setChatActionsCallbacks

- Kind: method
- Signature: (self, callbacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callbacks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.subscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.ClientChat.unsubscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ClientChat.LOG_CURRENT_EXCEPTION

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

### ClientChat.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### ClientChat.LOG_ERROR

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

### ClientChat.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientChat.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.SequenceIDGenerator"
}

### ClientChat.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientChat.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.SequenceIDGenerator"
}

### ClientChat.USER_SEARCH_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "OFFLINE", 
    "ONLINE"
  ], 
  "bases": []
}

### ClientChat.buildChatActionData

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

### ClientChat.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientChat.isCommandMessage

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

### ClientChat.parseCommandMessage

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ClientChat.ChatCommandError — DECLARES_METHOD → ClientChat.ChatCommandError._getMessage (Runtime class dictionary)
- ClientChat.ChatCommandError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- ClientChat.ChatCommandInCooldown — INHERITS → chat_shared.ChatCommandError (Runtime class __bases__)
- ClientChat.ChatError — DECLARES_METHOD → ClientChat.ChatError._ChatError__get_message (Runtime class dictionary)
- ClientChat.ChatError — DECLARES_METHOD → ClientChat.ChatError._getMessage (Runtime class dictionary)
- ClientChat.ChatError — DECLARES_PROPERTY → ClientChat.ChatError.message (Runtime property descriptor)
- ClientChat.ChatError — DECLARES_PROPERTY → ClientChat.ChatError.messageArgs (Runtime property descriptor)
- ClientChat.ChatError — DECLARES_PROPERTY → ClientChat.ChatError.response (Runtime property descriptor)
- ClientChat.ChatError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__baseChannelChatCommand (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__baseChatCommand (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__baseInviteCommand (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__dataTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__getChatActionCallbacks (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__inviteDataTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__onReceiveInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__receiveStreamedData (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__systemMessageTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._processChatError (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.acceptPrebattleInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.acquireRequestID (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.addFriend (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.addIgnored (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.broadcast (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.createBarterInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.createChatChannel (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.createPrebattleInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.createPrivate (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.destroyChatChannel (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.enterChat (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.findChatChannels (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.findUsers (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.getActiveInvites (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.getArchiveInvites (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.getChannelInfoById (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.leaveChat (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.logVivoxLogin (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.onChatAction (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.onChatActionFailure (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.rejectInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.removeFriend (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.removeIgnored (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestChatChannelMembers (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestChatChannelMembersCount (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestFriendStatus (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestLastSysMessages (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestSystemChatChannels (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestUsersRoster (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestVOIPCredentials (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.sendChannelChatCommand (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.setChatActionsCallbacks (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.subscribeChatAction (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.unsubscribeChatAction (Runtime class dictionary)
- ClientChat.ClientChat — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientChat.SequenceIDGenerator — DECLARES_METHOD → ClientChat.SequenceIDGenerator.clear (Runtime class dictionary)
- ClientChat.SequenceIDGenerator — DECLARES_METHOD → ClientChat.SequenceIDGenerator.max (Runtime class dictionary)
- ClientChat.SequenceIDGenerator — DECLARES_METHOD → ClientChat.SequenceIDGenerator.next (Runtime class dictionary)
- ClientChat.SequenceIDGenerator — DECLARES_PROPERTY → ClientChat.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- ClientChat.SequenceIDGenerator — DECLARES_PROPERTY → ClientChat.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- ClientChat.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientChat.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientChat — IMPORTS → BigWorld (Runtime module namespace reference)
- ClientChat — IMPORTS → Event (Runtime module namespace reference)
- ClientChat — IMPORTS → chat_shared (Runtime module namespace reference)
- ClientChat — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- ClientChat — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- ClientChat — IMPORTS → time (Runtime module namespace reference)
- ClientChat — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:44Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 68 relationships.
