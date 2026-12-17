# messenger.proto.xmpp.messages.muc runtime API

- Module: messenger.proto.xmpp.messages.muc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:40Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.messages.muc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ACTION_RESULT", 
    "CHANNEL_ERROR_ID", 
    "CLIENT_ACTION_ID", 
    "CLIENT_ERROR_ID", 
    "ChatProvider", 
    "ClanJoinAction", 
    "ClientActionError", 
    "ClientChannelError", 
    "ClientHolder", 
    "CreateAction", 
    "ENTRY_STEP", 
    "ERROR_TYPE", 
    "IQ_TYPE", 
    "JoinAction", 
    "LazyJoinAction", 
    "LazyLeaveAction", 
    "LeaveAction", 
    "MESSAGE_TYPE", 
    "MUCProvider", 
    "MUC_STATUS", 
    "PRESENCE", 
    "_LOG", 
    "_RoomAction", 
    "absolute_import", 
    "chat_ext", 
    "disco", 
    "entities", 
    "errors", 
    "g_logOutput", 
    "g_messengerEvents", 
    "g_settings", 
    "jid_entity", 
    "listitems", 
    "utils", 
    "viewvalues"
  ]
}

### messenger.proto.xmpp.messages.muc.ACTION_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ADD_TO_STORAGE", 
    "DO_NOTHING", 
    "LAZY_JOIN", 
    "LAZY_LEAVE", 
    "REMOVE_FROM_STORAGE", 
    "SHOW_ROOM"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### messenger.proto.xmpp.messages.muc.CHANNEL_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "NAME_ALREADY_EXISTS", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "PASSWORDS_NOT_EQUALS", 
    "PASSWORD_EMPTY", 
    "PASSWORD_INVALID", 
    "RETYPE_EMPTY", 
    "RETYPE_INVALID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc.CLIENT_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc.CLIENT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc.ChatProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_addChannel", 
    "_getChannelsIterator", 
    "_removeChannel", 
    "_repeatMessage", 
    "_searchChannel", 
    "addMessage", 
    "channelsStorage", 
    "clear", 
    "getChannelByJID", 
    "getChannelByName", 
    "handleIQ", 
    "handlePresence", 
    "hasChannel", 
    "playerCtx", 
    "release", 
    "restore", 
    "sendMessage", 
    "setUserAction", 
    "suspend", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.messages.muc.ChatProvider._addChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "channel", 
      "byAction", 
      "isJoined"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider._getChannelsIterator

- Kind: method
- Signature: (self, msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgType"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider._removeChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider._repeatMessage

- Kind: method
- Signature: (self, channel, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "channel", 
      "body", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider._searchChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.addMessage

- Kind: method
- Signature: (self, jid, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.getChannelByJID

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.getChannelByName

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iqID", 
      "iqType", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.hasChannel

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.release

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.restore

- Kind: method
- Signature: (self, jid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.sendMessage

- Kind: method
- Signature: (self, jid, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "jid", 
      "body", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.setUserAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ChatProvider.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/provider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClanJoinAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getActionID", 
    "_join", 
    "_leave", 
    "_remove"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc.JoinAction"
  ]
}

### messenger.proto.xmpp.messages.muc.ClanJoinAction._getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClanJoinAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClanJoinAction._join

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClanJoinAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClanJoinAction._leave

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClanJoinAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClanJoinAction._remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClanJoinAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClientActionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_action", 
    "createAction", 
    "getActionID", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.messages.muc.ClientActionError.createAction

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientActionError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClientActionError.getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientActionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClientActionError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientActionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClientChannelError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.messages.muc.ClientChannelError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientChannelError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClientHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_clearClient", 
    "_client", 
    "_setClient", 
    "client"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc.ClientHolder._clearClient

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClientHolder._client

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientHolder", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16471, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClientHolder._setClient

- Kind: method
- Signature: (cls, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ClientHolder.client

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.CreateAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_doStart", 
    "_getActionID", 
    "_join", 
    "_leave", 
    "_setIQError", 
    "_setIQResult"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc._RoomAction"
  ]
}

### messenger.proto.xmpp.messages.muc.CreateAction._doStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.CreateAction._getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.CreateAction._join

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.CreateAction._leave

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.CreateAction._setIQError

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.CreateAction._setIQResult

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.ENTRY_STEP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GET_DISCO_INFO", 
    "PASSWORD_REQUIRED", 
    "SEND_PRESENCE", 
    "SET_DATA_FORM", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### messenger.proto.xmpp.messages.muc.ERROR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTH", 
    "CANCEL", 
    "MODIFY", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc.IQ_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc.JoinAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doStart", 
    "_getActionID", 
    "_join", 
    "_leave", 
    "_setIQResult"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc._RoomAction"
  ]
}

### messenger.proto.xmpp.messages.muc.JoinAction._doStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.JoinAction._getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.JoinAction._join

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.JoinAction._leave

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.JoinAction._setIQResult

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.LazyJoinAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doStart", 
    "_join"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc.JoinAction"
  ]
}

### messenger.proto.xmpp.messages.muc.LazyJoinAction._doStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.LazyJoinAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.LazyJoinAction._join

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.LazyJoinAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.LazyLeaveAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_leave"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc.LeaveAction"
  ]
}

### messenger.proto.xmpp.messages.muc.LazyLeaveAction._leave

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.LazyLeaveAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.LeaveAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doStart", 
    "_getActionID", 
    "_join", 
    "_leave"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc._RoomAction"
  ]
}

### messenger.proto.xmpp.messages.muc.LeaveAction._doStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.LeaveAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.LeaveAction._getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.LeaveAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.LeaveAction._join

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.LeaveAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.LeaveAction._leave

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.LeaveAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc.MUCProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_MUCProvider__actions", 
    "_MUCProvider__addMember", 
    "_MUCProvider__filterActions", 
    "_MUCProvider__isAccountInited", 
    "_MUCProvider__removeMember", 
    "_searchChannel", 
    "addMessage", 
    "clear", 
    "createJoinAction", 
    "createLeaveAction", 
    "createRoom", 
    "handleIQ", 
    "handlePresence", 
    "handlePresenceError", 
    "joinToRoom", 
    "leaveFromRoom", 
    "release", 
    "restore", 
    "suspend"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.provider.ChatProvider"
  ]
}

### messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__addMember

- Kind: method
- Signature: (self, jid, dbID, nickname, presence, mucInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "jid", 
      "dbID", 
      "nickname", 
      "presence", 
      "mucInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__filterActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__removeMember

- Kind: method
- Signature: (self, jid, dbID, nickname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "jid", 
      "dbID", 
      "nickname"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider._searchChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.addMessage

- Kind: method
- Signature: (self, jid, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.createJoinAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "channel", 
      "initResult", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.createLeaveAction

- Kind: method
- Signature: (channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.createRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "password", 
      "initResult"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "16"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iqID", 
      "iqType", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.handlePresenceError

- Kind: method
- Signature: (self, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.joinToRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "roomJID", 
      "password", 
      "name", 
      "initResult"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "16"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.leaveFromRoom

- Kind: method
- Signature: (self, roomJID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roomJID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.release

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "excludeLazy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.restore

- Kind: method
- Signature: (self, jid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUCProvider.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.MUC_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CREATE_ROOM", 
    "INCLUDE_PRESENCE_STANZA", 
    "SELF_PRESENCE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc.PRESENCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc._LOG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BLOCK_LIST", 
    "CONNECTION", 
    "GENERIC", 
    "GLOOX_SOURCE", 
    "GLOOX_XML", 
    "GROUP", 
    "LOGIN", 
    "MESSAGE", 
    "OBSOLETE", 
    "PY_WRAPPER", 
    "RESOURCE", 
    "ROSTER", 
    "SETTINGS", 
    "SUBSCRIPTION", 
    "SYNC", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.muc._RoomAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_doStart", 
    "_getActionID", 
    "_getUserJID", 
    "_iqID", 
    "_join", 
    "_leave", 
    "_name", 
    "_remove", 
    "_result", 
    "_room", 
    "_sendIQ", 
    "_sendPresence", 
    "_setIQError", 
    "_setIQResult", 
    "_setPresenceError", 
    "_step", 
    "clear", 
    "getResult", 
    "getRoom", 
    "getRoomJID", 
    "getRoomName", 
    "getStep", 
    "isRunning", 
    "isUserAction", 
    "setIQ", 
    "setPassword", 
    "setPresence", 
    "setPresenceError", 
    "start"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.messages.muc._RoomAction._doStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._getUserJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._join

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._leave

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._sendIQ

- Kind: method
- Signature: (self, query)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "query"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._sendPresence

- Kind: method
- Signature: (self, presence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._setIQError

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._setIQResult

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction._setPresenceError

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.getResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.getRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.getRoomJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.getRoomName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.getStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.isUserAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.setIQ

- Kind: method
- Signature: (self, iqID, iqType, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iqID", 
      "iqType", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.setPassword

- Kind: method
- Signature: (self, password)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.setPresence

- Kind: method
- Signature: (self, jid, dbID, nickname, presence, mucInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "jid", 
      "dbID", 
      "nickname", 
      "presence", 
      "mucInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.setPresenceError

- Kind: method
- Signature: (self, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc._RoomAction.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/muc.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.messages.muc.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.muc.viewvalues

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

- messenger.proto.xmpp.messages.muc.ACTION_RESULT — INHERITS → __builtin__.int (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.CHANNEL_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.CLIENT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider._addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider._getChannelsIterator (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider._removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.getChannelByJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.getChannelByName (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.hasChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ChatProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClanJoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClanJoinAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClanJoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClanJoinAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClanJoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClanJoinAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClanJoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClanJoinAction._remove (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClanJoinAction — INHERITS → messenger.proto.xmpp.messages.muc.JoinAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClientActionError.createAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClientActionError.getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClientActionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientActionError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClientChannelError — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClientChannelError.createError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientChannelError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.CreateAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.CreateAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.CreateAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.CreateAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.CreateAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.CreateAction._setIQError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.CreateAction._setIQResult (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction — INHERITS → messenger.proto.xmpp.messages.muc._RoomAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ENTRY_STEP — INHERITS → __builtin__.int (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ERROR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.JoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.JoinAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.JoinAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.JoinAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.JoinAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.JoinAction._setIQResult (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction — INHERITS → messenger.proto.xmpp.messages.muc._RoomAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.LazyJoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.LazyJoinAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LazyJoinAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.LazyJoinAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LazyJoinAction — INHERITS → messenger.proto.xmpp.messages.muc.JoinAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.LazyLeaveAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.LazyLeaveAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LazyLeaveAction — INHERITS → messenger.proto.xmpp.messages.muc.LeaveAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.LeaveAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.LeaveAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LeaveAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.LeaveAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LeaveAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.LeaveAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LeaveAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.LeaveAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LeaveAction — INHERITS → messenger.proto.xmpp.messages.muc._RoomAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__addMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__filterActions (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__removeMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.createJoinAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.createLeaveAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.createRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.joinToRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.leaveFromRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.muc.MUCProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider — INHERITS → messenger.proto.xmpp.messages.provider.ChatProvider (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.MUC_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc._LOG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._getUserJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._remove (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._sendIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._sendPresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._setIQError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._setIQResult (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction._setPresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.getResult (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.getRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.getRoomJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.getRoomName (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.getStep (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.isRunning (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.isUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.setIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.setPassword (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.setPresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.setPresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — DECLARES_METHOD → messenger.proto.xmpp.messages.muc._RoomAction.start (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.messages.muc — IMPORTS → gui.shared.utils (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc — IMPORTS → messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc — IMPORTS → messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc — IMPORTS → messenger.proto.xmpp.extensions.disco (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc — IMPORTS → messenger.proto.xmpp.jid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:40Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 118 relationships.
