# messenger.proto.bw.ClanListener runtime API

- Module: messenger.proto.bw.ClanListener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:22Z
- Symbols: 107
- Resources: 0

## Runtime symbols

### messenger.proto.bw.ClanListener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BWClanChannelFindCriteria", 
    "BigWorld", 
    "ChannelsStorage", 
    "ClanInfo", 
    "ClanListener", 
    "CurrentLobbyUserEntity", 
    "GAME_ONLINE_STATUS", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "SharedUserEntity", 
    "USER_TAG", 
    "UsersStorage", 
    "_INIT_STEPS", 
    "absolute_import", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "getPlayerDatabaseID", 
    "viewitems"
  ]
}

### messenger.proto.bw.ClanListener.BWClanChannelFindCriteria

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

### messenger.proto.bw.ClanListener.BWClanChannelFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.BWClanChannelFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/find_criteria.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.ChannelsStorage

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

### messenger.proto.bw.ClanListener.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage", 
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

### messenger.proto.bw.ClanListener.ClanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ClanListener.ClanInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.ClanInfo.isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.ClanInfo.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.ClanListener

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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onChannelDestroyed

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onChannelInited

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__clearClanChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__findClanChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__initClanChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__pc_onClanInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__pe_onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__refreshClanMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.ClanListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener", 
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

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getGuiType", 
    "getTags", 
    "isCurrentPlayer", 
    "isOnline"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.CurrentLobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.CurrentLobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.CurrentLobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.CurrentLobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IN_CLAN_CHAT", 
    "IN_SEARCH", 
    "ONLINE", 
    "UNDEFINED", 
    "addBit", 
    "removeBit", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.addBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.removeBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.update

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.LOG_DEBUG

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

### messenger.proto.bw.ClanListener.LOG_ERROR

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

### messenger.proto.bw.ClanListener.MessengerStorageDescriptor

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

### messenger.proto.bw.ClanListener.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.MessengerStorageDescriptor", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage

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

### messenger.proto.bw.ClanListener.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage", 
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

### messenger.proto.bw.ClanListener.SharedUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.bw.ClanListener.SharedUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.SharedUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.SharedUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.SharedUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw.ClanListener.USER_TAG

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

### messenger.proto.bw.ClanListener.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.USER_TAG", 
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

### messenger.proto.bw.ClanListener.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.USER_TAG", 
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

### messenger.proto.bw.ClanListener.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.USER_TAG", 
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

### messenger.proto.bw.ClanListener.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.USER_TAG", 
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

### messenger.proto.bw.ClanListener.UsersStorage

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

### messenger.proto.bw.ClanListener.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage", 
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

### messenger.proto.bw.ClanListener._INIT_STEPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CLAN_INFO_RECEIVED", 
    "LIST_INITED", 
    "MEMBERS_LIST_RECEIVED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ClanListener.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### messenger.proto.bw.ClanListener.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ClanListener.viewitems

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

- messenger.proto.bw.ClanListener.BWClanChannelFindCriteria — DECLARES_METHOD → messenger.proto.bw.ClanListener.BWClanChannelFindCriteria.filter (Runtime class dictionary)
- messenger.proto.bw.ClanListener.BWClanChannelFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ClanListener.ClanInfo — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanInfo — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanInfo — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanInfo.update (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onChannelInited (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onMembersListChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__clearClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__findClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__initClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__pc_onClanInfoChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__pe_onClanMembersListChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener._ClanListener__refreshClanMembers (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener.start (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — DECLARES_METHOD → messenger.proto.bw.ClanListener.ClanListener.stop (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.getGuiType (Runtime class dictionary)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.getTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.bw.ClanListener.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw.ClanListener.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ClanListener.SharedUserEntity — DECLARES_METHOD → messenger.proto.bw.ClanListener.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.SharedUserEntity — DECLARES_METHOD → messenger.proto.bw.ClanListener.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.bw.ClanListener.SharedUserEntity — DECLARES_METHOD → messenger.proto.bw.ClanListener.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw.ClanListener.SharedUserEntity — DECLARES_METHOD → messenger.proto.bw.ClanListener.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.bw.ClanListener.SharedUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.bw.ClanListener.USER_TAG — DECLARES_METHOD → messenger.proto.bw.ClanListener.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.USER_TAG — DECLARES_METHOD → messenger.proto.bw.ClanListener.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.USER_TAG — DECLARES_METHOD → messenger.proto.bw.ClanListener.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.USER_TAG — DECLARES_METHOD → messenger.proto.bw.ClanListener.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.all (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ClanListener.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ClanListener._INIT_STEPS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- messenger.proto.bw.ClanListener — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:22Z | runtime_introspection | Read-only REPL inventory: 107 symbols and 103 relationships.
