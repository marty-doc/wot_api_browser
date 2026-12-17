# messenger.proto.bw runtime API

- Module: messenger.proto.bw
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:18Z
- Symbols: 125
- Resources: 0

## Runtime symbols

### messenger.proto.bw

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BWProtoPlugin", 
    "BWServerSettings", 
    "CHAT_RESPONSES", 
    "ChannelsManager", 
    "ChatActionsListener", 
    "ClanListener", 
    "IProtoPlugin", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "PROTO_TYPE", 
    "ServiceChannelManager", 
    "UsersManager", 
    "absolute_import", 
    "bw_chat_string_utils", 
    "cooldown", 
    "entities", 
    "errors", 
    "find_criteria", 
    "g_messengerEvents", 
    "g_settings", 
    "limits", 
    "search_processors", 
    "wrappers"
  ]
}

### messenger.proto.bw.BWProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_BWProtoPlugin__defaultErrorHandler", 
    "_BWProtoPlugin__errorsHandlers", 
    "_BWProtoPlugin__getClanListener", 
    "_BWProtoPlugin__isConnected", 
    "_BWProtoPlugin__onActionFailure", 
    "_BWProtoPlugin__onChatBanned", 
    "_BWProtoPlugin__onCommandInCooldown", 
    "_BWProtoPlugin__onMemberBanned", 
    "_BWProtoPlugin__passError", 
    "_addChatActionsListeners", 
    "_removeChatActionsListeners", 
    "channels", 
    "clanListener", 
    "clear", 
    "connect", 
    "disconnect", 
    "isConnected", 
    "onChatActionFailure", 
    "serviceChannel", 
    "setFilters", 
    "users", 
    "view"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener", 
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__getClanListener

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onActionFailure

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onChatBanned

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onCommandInCooldown

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onMemberBanned

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__passError

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin._addChatActionsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin._removeChatActionsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin.onChatActionFailure

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.BWProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_ChannelsManager__makeMemberFromDict", 
    "_ChannelsManager__me_onUsersListReceived", 
    "_ChannelsManager__ms_onUserPreferencesUpdated", 
    "_ChannelsManager__onBroadcast", 
    "_ChannelsManager__onChannelDestroyed", 
    "_ChannelsManager__onChannelInfoUpdated", 
    "_ChannelsManager__onChannelNotExists", 
    "_ChannelsManager__onChatChannelCreated", 
    "_ChannelsManager__onCommandInCooldown", 
    "_ChannelsManager__onEnterChat", 
    "_ChannelsManager__onLeaveChat", 
    "_ChannelsManager__onMemberStatusUpdate", 
    "_ChannelsManager__onReceiveMembersDelta", 
    "_ChannelsManager__onRequestChannelMembers", 
    "_ChannelsManager__onRequestChannels", 
    "_ChannelsManager__onSelfEnterChat", 
    "_ChannelsManager__onSelfLeaveChat", 
    "_ChannelsManager__removeBattleChannels", 
    "addListeners", 
    "channelsStorage", 
    "clear", 
    "createChannel", 
    "exitFromChannel", 
    "exitFromLazyChannels", 
    "findChannels", 
    "joinToChannel", 
    "removeAllListeners", 
    "removeChannelFromClient", 
    "requestChannelMembers", 
    "sendCommand", 
    "sendMessage", 
    "setFiltersChain", 
    "switch", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__makeMemberFromDict

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__ms_onUserPreferencesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onBroadcast

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelDestroyed

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelInfoUpdated

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelNotExists

- Kind: method
- Signature: (self, _, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onChatChannelCreated

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onCommandInCooldown

- Kind: method
- Signature: (self, actionResponse, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionResponse", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onEnterChat

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onLeaveChat

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onMemberStatusUpdate

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onReceiveMembersDelta

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onRequestChannelMembers

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onRequestChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatAction", 
      "join"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onSelfEnterChat

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__onSelfLeaveChat

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager._ChannelsManager__removeBattleChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.createChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.exitFromChannel

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.exitFromLazyChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.findChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.joinToChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelID", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.removeAllListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.removeChannelFromClient

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.requestChannelMembers

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.sendCommand

- Kind: method
- Signature: (self, channelID, command, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelID", 
      "command"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw.ChannelsManager.sendMessage

- Kind: method
- Signature: (self, channelID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.setFiltersChain

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChannelsManager.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChannelsManager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChatActionsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addListener", 
    "handleChatActionFailureEvent", 
    "removeAllListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ChatActionsListener.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChatActionsListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "cid"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ChatActionsListener.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChatActionsListener.handleChatActionFailureEvent

- Kind: method
- Signature: (self, actionResponse, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChatActionsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionResponse", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChatActionsListener.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChatActionsListener.removeAllListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChatActionsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChatActionsListener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChatActionsListener.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChatActionsListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "cid"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ChatActionsListener.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClanListener__ce_onChannelDestroyed", 
    "_ClanListener__ce_onChannelInited", 
    "_ClanListener__ce_onMembersListChanged", 
    "_ClanListener__clearClanChannel", 
    "_ClanListener__findClanChannel", 
    "_ClanListener__initClanChannel", 
    "_ClanListener__pc_onClanInfoChanged", 
    "_ClanListener__pe_onClanMembersListChanged", 
    "_ClanListener__refreshClanMembers", 
    "channelsStorage", 
    "playerCtx", 
    "start", 
    "stop", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ClanListener._ClanListener__ce_onChannelDestroyed

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener._ClanListener__ce_onChannelInited

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener._ClanListener__ce_onMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener._ClanListener__clearClanChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener._ClanListener__findClanChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener._ClanListener__initClanChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener._ClanListener__pc_onClanInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener._ClanListener__pe_onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener._ClanListener__refreshClanMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ClanListener.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.IProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.IProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.IProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.IProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.IProtoPlugin.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.IProtoPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.IProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.IProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.IProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.LOG_DEBUG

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

### messenger.proto.bw.LOG_ERROR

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

### messenger.proto.bw.PROTO_TYPE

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

### messenger.proto.bw.ServiceChannelManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ServiceChannelManager__addClientMessage", 
    "_ServiceChannelManager__addServerMessage", 
    "_handleUnreadMessage", 
    "addListeners", 
    "clear", 
    "getMessage", 
    "getReadMessages", 
    "getUnreadCount", 
    "handleUnreadMessages", 
    "onReceivePersonalSysMessage", 
    "onReceiveSysMessage", 
    "pushClientMessage", 
    "pushClientSysMessage", 
    "requestLastServiceMessages", 
    "resetUnreadCount", 
    "switch"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

### messenger.proto.bw.ServiceChannelManager._ServiceChannelManager__addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "message", 
      "msgType", 
      "isAlert", 
      "auxData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager._ServiceChannelManager__addServerMessage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.ServiceChannelManager._handleUnreadMessage

- Kind: method
- Signature: (self, isServerMsg, clientID, formatted, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isServerMsg", 
      "clientID", 
      "formatted", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.getMessage

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.getReadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.getUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.handleUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.onReceivePersonalSysMessage

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.onReceiveSysMessage

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.pushClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "message", 
      "msgType", 
      "isAlert", 
      "auxData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.pushClientSysMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "message", 
      "msgType", 
      "isAlert", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.requestLastServiceMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.resetUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ServiceChannelManager.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ServiceChannelManager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_UsersManager__addContactsListeners", 
    "_UsersManager__ce_onConnectStateChanged", 
    "_UsersManager__onAddFriend", 
    "_UsersManager__onAddIgnored", 
    "_UsersManager__onCommandInCooldown", 
    "_UsersManager__onFriendStatusUpdate", 
    "_UsersManager__onIncorrectCharacter", 
    "_UsersManager__onRemoveFriend", 
    "_UsersManager__onRemoveIgnored", 
    "_UsersManager__onRosterReceived", 
    "_UsersManager__onSetMuted", 
    "_UsersManager__onUnsetMuted", 
    "_UsersManager__onUserRosterChange", 
    "_UsersManager__onUserRosterRemoved", 
    "addFriend", 
    "addIgnored", 
    "addListeners", 
    "clear", 
    "createPrivateChannel", 
    "removeAllListeners", 
    "removeFriend", 
    "removeIgnored", 
    "requestFriendStatus", 
    "requestUsersRoster", 
    "setMuted", 
    "switch", 
    "unsetMuted", 
    "usersStorage", 
    "view"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

### messenger.proto.bw.UsersManager._UsersManager__addContactsListeners

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager._UsersManager__ce_onConnectStateChanged

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onAddFriend

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onAddIgnored

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onCommandInCooldown

- Kind: method
- Signature: (self, actionResponse, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionResponse", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onFriendStatusUpdate

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onIncorrectCharacter

- Kind: method
- Signature: (self, actionResponse, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionResponse", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onRemoveFriend

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onRemoveIgnored

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onRosterReceived

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onSetMuted

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onUnsetMuted

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onUserRosterChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chatAction", 
      "actionID", 
      "include", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager._UsersManager__onUserRosterRemoved

- Kind: method
- Signature: (self, chatAction, actionID, exclude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chatAction", 
      "actionID", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager.addFriend

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager.addIgnored

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager.addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager.createPrivateChannel

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "friendID", 
      "friendName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager.removeAllListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager.removeFriend

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager.removeIgnored

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager.requestFriendStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager.requestUsersRoster

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager.setMuted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/UsersManager.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.UsersManager.unsetMuted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.UsersManager.view

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.UsersManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onActionFailure (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onChatBanned (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onMemberBanned (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__passError (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin._addChatActionsListeners (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin._removeChatActionsListeners (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin.onChatActionFailure (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw.BWProtoPlugin.view (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin — INHERITS → messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.BWProtoPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__makeMemberFromDict (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onBroadcast (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelDestroyed (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelInfoUpdated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelNotExists (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onChatChannelCreated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onEnterChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onLeaveChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onMemberStatusUpdate (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onReceiveMembersDelta (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onRequestChannelMembers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onRequestChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onSelfEnterChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__onSelfLeaveChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager._ChannelsManager__removeBattleChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.clear (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.createChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.exitFromChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.exitFromLazyChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.findChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.joinToChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.removeChannelFromClient (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.requestChannelMembers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.sendCommand (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.sendMessage (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.setFiltersChain (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.switch (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager — INHERITS → messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__ce_onChannelInited (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__ce_onMembersListChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__clearClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__findClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__initClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__pc_onClanInfoChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__pe_onClanMembersListChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener._ClanListener__refreshClanMembers (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.start (Runtime class dictionary)
- messenger.proto.bw.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.stop (Runtime class dictionary)
- messenger.proto.bw.ClanListener — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager._ServiceChannelManager__addClientMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager._ServiceChannelManager__addServerMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager._handleUnreadMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.clear (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.getMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.getReadMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.getUnreadCount (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.handleUnreadMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.onReceivePersonalSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.onReceiveSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.pushClientMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.pushClientSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.requestLastServiceMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.resetUnreadCount (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.switch (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager — INHERITS → messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__addContactsListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__ce_onConnectStateChanged (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onAddFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onAddIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onFriendStatusUpdate (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onIncorrectCharacter (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onRemoveFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onRemoveIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onRosterReceived (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onSetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onUnsetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onUserRosterChange (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager._UsersManager__onUserRosterRemoved (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.addFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.addIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.clear (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.createPrivateChannel (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.removeFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.removeIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.requestFriendStatus (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.requestUsersRoster (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.setMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.switch (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.unsetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager — DECLARES_METHOD → messenger.proto.bw.UsersManager.view (Runtime class dictionary)
- messenger.proto.bw.UsersManager — INHERITS → messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.BWServerSettings (Runtime module namespace reference)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.bw_chat_string_utils (Runtime module namespace reference)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.cooldown (Runtime module namespace reference)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.entities (Runtime module namespace reference)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.errors (Runtime module namespace reference)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.find_criteria (Runtime module namespace reference)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.limits (Runtime module namespace reference)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.search_processors (Runtime module namespace reference)
- messenger.proto.bw — IMPORTS → messenger.proto.bw.wrappers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:18Z | runtime_introspection | Read-only REPL inventory: 125 symbols and 132 relationships.
