# messenger.proto.xmpp.messages.manager runtime API

- Module: messenger.proto.xmpp.messages.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:39Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.messages.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION_RESULT", 
    "CLIENT_ACTION_ID", 
    "ChannelsStorage", 
    "ChatCoolDownError", 
    "ChatSessionsProvider", 
    "ClientEventsHandler", 
    "MESSAGE_TYPE", 
    "MESSAGE_TYPE_TO_ATTR", 
    "MUCProvider", 
    "MessageLimits", 
    "MessagesManager", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "QUERY_SIGN", 
    "USER_TAG", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XmppCooldownManager", 
    "_EVENT", 
    "_REQUIRED_USER_TAGS", 
    "absolute_import", 
    "chat_ext", 
    "createServerActionMessageError", 
    "entities", 
    "find_criteria", 
    "g_messengerEvents", 
    "g_settings", 
    "jid_entity", 
    "xmpp_query"
  ]
}

### messenger.proto.xmpp.messages.manager.ACTION_RESULT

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

### messenger.proto.xmpp.messages.manager.CLIENT_ACTION_ID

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

### messenger.proto.xmpp.messages.manager.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "clear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatCoolDownError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientActionError"
  ]
}

### messenger.proto.xmpp.messages.manager.ChatCoolDownError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatCoolDownError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_ChatSessionsProvider__addSession", 
    "_ChatSessionsProvider__gameSession", 
    "_ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText", 
    "_ChatSessionsProvider__getPrivateMessagesForbiddenText", 
    "_ChatSessionsProvider__historyRQ", 
    "_ChatSessionsProvider__removeSession", 
    "_repeatMessage", 
    "_searchChannel", 
    "addMessage", 
    "clear", 
    "handleIQ", 
    "release", 
    "requestHistory", 
    "restore", 
    "sendNonFriendMessagesRestrictedNotification", 
    "sendPrivateMessagesRestrictedNotification", 
    "setContactPresence", 
    "setUserAction", 
    "startSession", 
    "stopSession", 
    "suspend"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.provider.ChatProvider"
  ]
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__addSession

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "session", 
      "contactDBID", 
      "byAction"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__getPrivateMessagesForbiddenText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__removeSession

- Kind: method
- Signature: (self, session)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "session"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._repeatMessage

- Kind: method
- Signature: (self, channel, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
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
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._searchChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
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
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.addMessage

- Kind: method
- Signature: (self, jid, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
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
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.requestHistory

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.restore

- Kind: method
- Signature: (self, jid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.sendNonFriendMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.sendPrivateMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.setContactPresence

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.setUserAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.startSession

- Kind: method
- Signature: (self, jid, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.stopSession

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/chat_session.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ClientEventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_client", 
    "clear", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.messages.manager.ClientEventsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ClientEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ClientEventsHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ClientEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.ClientEventsHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.ClientEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MESSAGE_TYPE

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

### messenger.proto.xmpp.messages.manager.MUCProvider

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

### messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__addMember

- Kind: method
- Signature: (self, jid, dbID, nickname, presence, mucInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__filterActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__removeMember

- Kind: method
- Signature: (self, jid, dbID, nickname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider._searchChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.addMessage

- Kind: method
- Signature: (self, jid, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.createJoinAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.createLeaveAction

- Kind: method
- Signature: (channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.createRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.handlePresenceError

- Kind: method
- Signature: (self, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.joinToRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.leaveFromRoom

- Kind: method
- Signature: (self, roomJID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.release

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.restore

- Kind: method
- Signature: (self, jid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MUCProvider.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider", 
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

### messenger.proto.xmpp.messages.manager.MessageLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoLimits"
  ]
}

### messenger.proto.xmpp.messages.manager.MessageLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessageLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_limits.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessageLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessageLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_limits.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessageLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessageLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_limits.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_MessagesManager__chatSessions", 
    "_MessagesManager__clearData", 
    "_MessagesManager__cooldown", 
    "_MessagesManager__cs_onChannelsRestoredFromCache", 
    "_MessagesManager__handleDisconnected", 
    "_MessagesManager__handleIQ", 
    "_MessagesManager__handleLogin", 
    "_MessagesManager__handleMessage", 
    "_MessagesManager__handleMessageError", 
    "_MessagesManager__handlePresence", 
    "_MessagesManager__handlePresenceError", 
    "_MessagesManager__limits", 
    "_MessagesManager__me_onUserActionReceived", 
    "_MessagesManager__me_onUserStatusUpdated", 
    "_MessagesManager__me_onUsersListReceived", 
    "_MessagesManager__msgFilters", 
    "_MessagesManager__muc", 
    "_MessagesManager__pending", 
    "_MessagesManager__receivedTags", 
    "_MessagesManager__setJoined", 
    "_addCommonChannelToStorage", 
    "_addSysChannelsToStorage", 
    "channelsStorage", 
    "clear", 
    "createUserRoom", 
    "isInCooldown", 
    "joinToMUC", 
    "leaveFromMUC", 
    "registerHandlers", 
    "requestChatSessionHistory", 
    "sendChatMessage", 
    "sendGroupChatMessage", 
    "sendNonFriendMessagesRestrictedNotification", 
    "sendPrivateMessagesRestrictedNotification", 
    "setFilters", 
    "startChatSession", 
    "stopChatSession", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__clearData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache

- Kind: method
- Signature: (self, stateGenerator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateGenerator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleDisconnected

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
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
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleMessage

- Kind: method
- Signature: (self, _, msgType, body, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "_", 
      "msgType", 
      "body", 
      "jid", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleMessageError

- Kind: method
- Signature: (self, _, __, ___, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "_", 
      "__", 
      "___", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handlePresenceError

- Kind: method
- Signature: (self, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUserActionReceived

- Kind: method
- Signature: (self, actionID, contact, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUserStatusUpdated

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isJoined"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._addCommonChannelToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager._addSysChannelsToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.createUserRoom

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.joinToMUC

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.leaveFromMUC

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.requestChatSessionHistory

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.sendChatMessage

- Kind: method
- Signature: (self, jid, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.sendGroupChatMessage

- Kind: method
- Signature: (self, jid, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.sendNonFriendMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.sendPrivateMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.setFilters

- Kind: method
- Signature: (self, msgFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.startChatSession

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.stopChatSession

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessagesManager.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.PROTO_TYPE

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

### messenger.proto.xmpp.messages.manager.QUERY_SIGN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCOUNT_NAME", 
    "DATABASE_ID", 
    "GROUP_NAME", 
    "NOTE_TEXT", 
    "OPT_GROUP_NAME", 
    "SHADOW_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.manager.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.manager.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.XMPP_MUC_CHANNEL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.manager.XmppCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### messenger.proto.xmpp.messages.manager.XmppCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.XmppCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppCooldownManager.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.XmppCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.XmppCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppCooldownManager.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager._EVENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CONNECTED", 
    "DISCONNECTED", 
    "IQ", 
    "LOG", 
    "LOGIN", 
    "MESSAGE", 
    "MESSAGE_ERROR", 
    "PRESENCE", 
    "PRESENCE_ERROR", 
    "ROSTER_ITEM_REMOVED", 
    "ROSTER_ITEM_SET", 
    "ROSTER_QUERY", 
    "ROSTER_RESULT", 
    "SUBSCRIPTION_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.manager.createServerActionMessageError

- Kind: function
- Signature: (actionID, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.manager.xmpp_query

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "messenger.proto.xmpp.decorators.local_query"
  ]
}

### messenger.proto.xmpp.messages.manager.xmpp_query._validate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.manager.xmpp_query", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.messages.manager.ACTION_RESULT — INHERITS → __builtin__.int (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ChatCoolDownError — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatCoolDownError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatCoolDownError — INHERITS → messenger.proto.shared_errors.ClientActionError (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__addSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__getPrivateMessagesForbiddenText (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__removeSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.requestHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.setContactPresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.startSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.stopSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ChatSessionsProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider — INHERITS → messenger.proto.xmpp.messages.provider.ChatProvider (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ClientEventsHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__addMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__filterActions (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__removeMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.createJoinAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.createLeaveAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.createRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.joinToRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.leaveFromRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MUCProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider — INHERITS → messenger.proto.xmpp.messages.provider.ChatProvider (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MessageLimits — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessageLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessageLimits — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessageLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessageLimits — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessageLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessageLimits — INHERITS → messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__clearData (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleMessageError (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUserActionReceived (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__setJoined (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._addCommonChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager._addSysChannelsToStorage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.createUserRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.isInCooldown (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.joinToMUC (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.leaveFromMUC (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.requestChatSessionHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.sendChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.sendGroupChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.startChatSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.stopChatSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessagesManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.QUERY_SIGN — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.XMPP_MUC_CHANNEL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.XmppCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.XmppCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.XmppCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.XmppCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.XmppCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager._EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.xmpp_query — DECLARES_METHOD → messenger.proto.xmpp.messages.manager.xmpp_query._validate (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.xmpp_query — INHERITS → messenger.proto.xmpp.decorators.local_query (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.messages.manager — IMPORTS → messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.messages.manager — IMPORTS → messenger.proto.xmpp.find_criteria (Runtime module namespace reference)
- messenger.proto.xmpp.messages.manager — IMPORTS → messenger.proto.xmpp.jid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:39Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 112 relationships.
