# messenger.proto.xmpp.spa_requesters runtime API

- Module: messenger.proto.xmpp.spa_requesters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:44Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.spa_requesters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AsyncNicknameResolver", 
    "CLIENT_ERROR_ID", 
    "CLIENT_LOG_AREA", 
    "ClientError", 
    "ClientEventsHandler", 
    "IQ_TYPE", 
    "MessengerStorageDescriptor", 
    "NicknameResolver", 
    "SharedUserEntity", 
    "UsersStorage", 
    "_EVENT", 
    "absolute_import", 
    "adisp_async", 
    "createServerIQError", 
    "g_logOutput", 
    "spa_resolver"
  ]
}

### messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "resolve"
  ], 
  "bases": [
    "messenger.proto.xmpp.spa_requesters.NicknameResolver"
  ]
}

### messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver.resolve

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.spa_requesters.CLIENT_ERROR_ID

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

### messenger.proto.xmpp.spa_requesters.CLIENT_LOG_AREA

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

### messenger.proto.xmpp.spa_requesters.ClientError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_error", 
    "_kwargs", 
    "createError", 
    "getErrorID", 
    "getErrorName", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

### messenger.proto.xmpp.spa_requesters.ClientError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.ClientError.getErrorID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.ClientError.getErrorName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.ClientError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.ClientEventsHandler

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

### messenger.proto.xmpp.spa_requesters.ClientEventsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientEventsHandler", 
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

### messenger.proto.xmpp.spa_requesters.ClientEventsHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientEventsHandler", 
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

### messenger.proto.xmpp.spa_requesters.ClientEventsHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientEventsHandler", 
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

### messenger.proto.xmpp.spa_requesters.IQ_TYPE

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

### messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor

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

### messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor", 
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

### messenger.proto.xmpp.spa_requesters.NicknameResolver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_NicknameResolver__doCallback", 
    "_NicknameResolver__handleDisconnected", 
    "_NicknameResolver__handleIQ", 
    "clear", 
    "registerHandlers", 
    "resolve", 
    "unregisterHandlers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__doCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__handleDisconnected

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver", 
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
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.NicknameResolver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.NicknameResolver.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.NicknameResolver.resolve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.NicknameResolver.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.SharedUserEntity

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

### messenger.proto.xmpp.spa_requesters.SharedUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.SharedUserEntity", 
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

### messenger.proto.xmpp.spa_requesters.SharedUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.SharedUserEntity", 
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

### messenger.proto.xmpp.spa_requesters.SharedUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.SharedUserEntity", 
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

### messenger.proto.xmpp.spa_requesters.SharedUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.SharedUserEntity", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage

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

### messenger.proto.xmpp.spa_requesters.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage", 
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

### messenger.proto.xmpp.spa_requesters._EVENT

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

### messenger.proto.xmpp.spa_requesters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.createServerIQError

- Kind: function
- Signature: (pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.spa_requesters.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver.resolve (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver — INHERITS → messenger.proto.xmpp.spa_requesters.NicknameResolver (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.CLIENT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.CLIENT_LOG_AREA — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.ClientError — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.ClientError.createError (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientError — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.ClientError.getErrorID (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientError — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.ClientError.getErrorName (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientError — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.ClientError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientError — INHERITS → messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientEventsHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__doCallback (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.NicknameResolver.clear (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.NicknameResolver.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.NicknameResolver.resolve (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.NicknameResolver.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.spa_requesters.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters._EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.spa_requesters — IMPORTS → messenger.proto.xmpp.extensions.spa_resolver (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:44Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 63 relationships.
