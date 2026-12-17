# gui.clans.clan_cache runtime API

- Module: gui.clans.clan_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:41Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### gui.clans.clan_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "CLAN_MEMBER_FLAGS", 
    "CONST_CONTAINER", 
    "ClanInfo", 
    "Event", 
    "IItemsCache", 
    "LOG_ERROR", 
    "MessengerStorageDescriptor", 
    "ProviderNames", 
    "UsersStorage", 
    "_ClanCache", 
    "adisp_async", 
    "adisp_process", 
    "code2str", 
    "dependency", 
    "g_clanCache", 
    "getAccountDatabaseID", 
    "getClanRoleString", 
    "html", 
    "namedtuple", 
    "passCensor", 
    "typing"
  ]
}

### gui.clans.clan_cache.CLAN_MEMBER_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.clan_cache.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.clan_cache.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.ClanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getClanAbbrev", 
    "getClanName", 
    "getJoiningTime", 
    "getMembersFlags"
  ], 
  "bases": [
    "gui.clans.clan_cache.ClanInfo"
  ]
}

### gui.clans.clan_cache.ClanInfo.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.ClanInfo.getClanName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.ClanInfo.getJoiningTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.ClanInfo.getMembersFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.Event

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

### gui.clans.clan_cache.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.Event", 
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

### gui.clans.clan_cache.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.clans.clan_cache.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

### gui.clans.clan_cache.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

### gui.clans.clan_cache.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

### gui.clans.clan_cache.LOG_ERROR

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

### gui.clans.clan_cache.MessengerStorageDescriptor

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

### gui.clans.clan_cache.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.MessengerStorageDescriptor", 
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

### gui.clans.clan_cache.ProviderNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLAN_SUPPLY", 
    "MISSIONS", 
    "STRONGHOLD", 
    "STRONGHOLD_EVENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.clan_cache.UsersStorage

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

### gui.clans.clan_cache.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache.UsersStorage", 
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

### gui.clans.clan_cache._ClanCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_ClanCache__me_onClanMembersListChanged", 
    "_ClanCache__registerProvider", 
    "_ClanCache__startProviders", 
    "_ClanCache__stopProviders", 
    "_valueResponse", 
    "clanAbbrev", 
    "clanCommanderName", 
    "clanDBID", 
    "clanDescription", 
    "clanInfo", 
    "clanMembers", 
    "clanMotto", 
    "clanName", 
    "clanRole", 
    "clanSupplyProvider", 
    "clanTag", 
    "clear", 
    "fini", 
    "getClanEmblemTextureID", 
    "getClanRoleUserString", 
    "getFileFromServer", 
    "init", 
    "isClanLeader", 
    "isInClan", 
    "itemsCache", 
    "onAccountShowGUI", 
    "onAvatarBecomePlayer", 
    "onClanInfoReceived", 
    "onDisconnected", 
    "strongholdEventProvider", 
    "strongholdProvider", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.clan_cache._ClanCache._ClanCache__me_onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache._ClanCache__registerProvider

- Kind: method
- Signature: (self, providerName, providerClazz, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "providerName", 
      "providerClazz", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache._ClanCache__startProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache._ClanCache__stopProviders

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache._valueResponse

- Kind: method
- Signature: (self, resID, value, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resID", 
      "value", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanCommanderName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanMembers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanMotto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanSupplyProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clanTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.getClanEmblemTextureID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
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

### gui.clans.clan_cache._ClanCache.getClanRoleUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.getFileFromServer

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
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

### gui.clans.clan_cache._ClanCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.isClanLeader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.isInClan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.onAccountShowGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.onClanInfoReceived

- Kind: method
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "clanDBID", 
      "clanName", 
      "clanAbbrev", 
      "clanMotto", 
      "clanDescription"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_cache._ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_cache.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache._ClanCache.strongholdEventProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache._ClanCache.strongholdProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache.adisp_async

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

### gui.clans.clan_cache.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.code2str

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.clan_cache.getAccountDatabaseID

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
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.getClanRoleString

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "position"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_cache.namedtuple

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

### gui.clans.clan_cache.passCensor

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 43, 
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

- gui.clans.clan_cache.CLAN_MEMBER_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_cache.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_cache.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_cache.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_cache.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_cache.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_cache.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_cache.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_cache.ClanInfo — DECLARES_METHOD → gui.clans.clan_cache.ClanInfo.getClanAbbrev (Runtime class dictionary)
- gui.clans.clan_cache.ClanInfo — DECLARES_METHOD → gui.clans.clan_cache.ClanInfo.getClanName (Runtime class dictionary)
- gui.clans.clan_cache.ClanInfo — DECLARES_METHOD → gui.clans.clan_cache.ClanInfo.getJoiningTime (Runtime class dictionary)
- gui.clans.clan_cache.ClanInfo — DECLARES_METHOD → gui.clans.clan_cache.ClanInfo.getMembersFlags (Runtime class dictionary)
- gui.clans.clan_cache.ClanInfo — INHERITS → gui.clans.clan_cache.ClanInfo (Runtime class __bases__)
- gui.clans.clan_cache.Event — DECLARES_METHOD → gui.clans.clan_cache.Event.clear (Runtime class dictionary)
- gui.clans.clan_cache.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.clans.clan_cache.IItemsCache — DECLARES_METHOD → gui.clans.clan_cache.IItemsCache.fini (Runtime class dictionary)
- gui.clans.clan_cache.IItemsCache — DECLARES_METHOD → gui.clans.clan_cache.IItemsCache.init (Runtime class dictionary)
- gui.clans.clan_cache.IItemsCache — DECLARES_METHOD → gui.clans.clan_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.clans.clan_cache.IItemsCache — DECLARES_METHOD → gui.clans.clan_cache.IItemsCache.update (Runtime class dictionary)
- gui.clans.clan_cache.IItemsCache — DECLARES_PROPERTY → gui.clans.clan_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.clans.clan_cache.IItemsCache — DECLARES_PROPERTY → gui.clans.clan_cache.IItemsCache.items (Runtime property descriptor)
- gui.clans.clan_cache.IItemsCache — DECLARES_PROPERTY → gui.clans.clan_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.clans.clan_cache.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.clans.clan_cache.MessengerStorageDescriptor — DECLARES_METHOD → gui.clans.clan_cache.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.clans.clan_cache.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.clans.clan_cache.ProviderNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage._getCachedData (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage._setCachedData (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.addUser (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.all (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.clear (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getCount (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getList (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getUser (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.isClanMember (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.reduce (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.removeTags (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.removeUser (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.setUser (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — DECLARES_METHOD → gui.clans.clan_cache.UsersStorage.switch (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache._ClanCache__me_onClanMembersListChanged (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache._ClanCache__registerProvider (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache._ClanCache__startProviders (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache._ClanCache__stopProviders (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache._valueResponse (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.clear (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.fini (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.getClanEmblemTextureID (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.getClanRoleUserString (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.getFileFromServer (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.init (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.onAccountShowGUI (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.onAvatarBecomePlayer (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.onClanInfoReceived (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_METHOD → gui.clans.clan_cache._ClanCache.onDisconnected (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanAbbrev (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanCommanderName (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanDBID (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanDescription (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanInfo (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanMembers (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanMotto (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanName (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanRole (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanSupplyProvider (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.clanTag (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.isClanLeader (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.isInClan (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.strongholdEventProvider (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — DECLARES_PROPERTY → gui.clans.clan_cache._ClanCache.strongholdProvider (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_cache — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.clans.clan_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.clans.clan_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.clans.clan_cache — IMPORTS → helpers.html (Runtime module namespace reference)
- gui.clans.clan_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:41Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 93 relationships.
