# messenger.proto.xmpp.messages.provider runtime API

- Module: messenger.proto.xmpp.messages.provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:41Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.messages.provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ChannelsStorage", 
    "ChatProvider", 
    "ClientHolder", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "UsersStorage", 
    "XMPPChannelByJIDFindCriteria", 
    "XMPPChannelByNameFindCriteria", 
    "absolute_import", 
    "chat_ext", 
    "createChatBanError", 
    "find_criteria", 
    "g_messengerEvents"
  ]
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage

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

### messenger.proto.xmpp.messages.provider.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider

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

### messenger.proto.xmpp.messages.provider.ChatProvider._addChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider._getChannelsIterator

- Kind: method
- Signature: (self, msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider._removeChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider._repeatMessage

- Kind: method
- Signature: (self, channel, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider._searchChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.addMessage

- Kind: method
- Signature: (self, jid, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByJID

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByName

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.hasChannel

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.release

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.restore

- Kind: method
- Signature: (self, jid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.sendMessage

- Kind: method
- Signature: (self, jid, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.setUserAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ChatProvider.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider", 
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

### messenger.proto.xmpp.messages.provider.ClientHolder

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

### messenger.proto.xmpp.messages.provider.ClientHolder._clearClient

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder", 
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

### messenger.proto.xmpp.messages.provider.ClientHolder._client

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder", 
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

### messenger.proto.xmpp.messages.provider.ClientHolder._setClient

- Kind: method
- Signature: (cls, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder", 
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

### messenger.proto.xmpp.messages.provider.ClientHolder.client

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder", 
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

### messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor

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

### messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor", 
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

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "violatorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accAttrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "banInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### messenger.proto.xmpp.messages.provider.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/find_criteria.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/find_criteria.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.provider.createChatBanError

- Kind: function
- Signature: (banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "banInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 212, 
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

- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider._addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider._getChannelsIterator (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider._removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByName (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.hasChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ChatProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ClientHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider — IMPORTS → messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.messages.provider — IMPORTS → messenger.proto.xmpp.find_criteria (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:41Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 92 relationships.
