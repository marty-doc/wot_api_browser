# web.web_client_api.ui.chat runtime API

- Module: web.web_client_api.ui.chat
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:21Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.chat

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ChatWebApiMixin", 
    "Field", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "SPA_ID_TYPES", 
    "UsersStorage", 
    "W2CSchema", 
    "_OpenChatSchema", 
    "absolute_import", 
    "basestring", 
    "proto_getter", 
    "w2c"
  ]
}

### web.web_client_api.ui.chat.ChatWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "openChat", 
    "proto", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.chat.ChatWebApiMixin.openChat

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.ChatWebApiMixin"
}

### web.web_client_api.ui.chat.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.chat.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.Field"
}

### web.web_client_api.ui.chat.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.Field"
}

### web.web_client_api.ui.chat.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### web.web_client_api.ui.chat.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.MessengerStorageDescriptor"
}

### web.web_client_api.ui.chat.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### web.web_client_api.ui.chat.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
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

### web.web_client_api.ui.chat.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

### web.web_client_api.ui.chat.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.ui.chat._OpenChatSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "user_id", 
    "user_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.chat.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.chat.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### web.web_client_api.ui.chat.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.chat.proto_getter"
}

### web.web_client_api.ui.chat.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.ui.chat.ChatWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.chat.ChatWebApiMixin.openChat (Runtime class dictionary)
- web.web_client_api.ui.chat.ChatWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.chat.Field — DECLARES_METHOD → web.web_client_api.ui.chat.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.chat.Field — DECLARES_METHOD → web.web_client_api.ui.chat.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.chat.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.chat.MessengerStorageDescriptor — DECLARES_METHOD → web.web_client_api.ui.chat.MessengerStorageDescriptor.get (Runtime class dictionary)
- web.web_client_api.ui.chat.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- web.web_client_api.ui.chat.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage._getCachedData (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage._getServerRevKey (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage._setCachedData (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.addEmptyGroup (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.addUser (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.all (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.clear (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.clearBreakers (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getCount (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getEmptyGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getGroupsDict (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getList (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getOpenedGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getUser (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.getUserGuiType (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.isClanMember (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.isGroupEmpty (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.isGroupExists (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.markAsBreaker (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.reduce (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.removeTags (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.removeUser (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.setClanMembersList (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.setOpenedGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.setUser (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — DECLARES_METHOD → web.web_client_api.ui.chat.UsersStorage.switch (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- web.web_client_api.ui.chat.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.chat._OpenChatSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.chat.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.chat.proto_getter — DECLARES_METHOD → web.web_client_api.ui.chat.proto_getter.get (Runtime class dictionary)
- web.web_client_api.ui.chat.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:21Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 44 relationships.
