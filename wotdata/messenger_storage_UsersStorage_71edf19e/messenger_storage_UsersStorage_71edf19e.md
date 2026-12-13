# messenger.storage.UsersStorage runtime API

- Module: messenger.storage.UsersStorage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:37Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### messenger.storage.UsersStorage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BREAKERS_MAX_LENGTH", 
    "MESSENGER_SCOPE", 
    "RevCachedStorage", 
    "USER_GUI_TYPE", 
    "USER_TAG", 
    "UserEntityScope", 
    "UsersStorage", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "deque", 
    "lfilter", 
    "listvalues", 
    "logging", 
    "normalizeGroupId", 
    "typing", 
    "viewvalues"
  ]
}

### messenger.storage.UsersStorage.BREAKERS_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.storage.UsersStorage.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.storage.UsersStorage.RevCachedStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_RevCachedStorage__getServerRev", 
    "_RevCachedStorage__isRevRqSent", 
    "_RevCachedStorage__onSyncCompleted", 
    "_RevCachedStorage__record", 
    "_RevCachedStorage__reset", 
    "_RevCachedStorage__rev", 
    "_RevCachedStorage__setServerRev", 
    "_getServerRevKey", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "nextRev", 
    "restoreFromCache", 
    "settingsCache"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__getServerRev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__onSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__setServerRev

- Kind: method
- Signature: (self, rev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage.makeRecordInCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage.nextRev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.RevCachedStorage.restoreFromCache

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

### messenger.storage.UsersStorage.USER_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.storage.UsersStorage.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### messenger.storage.UsersStorage.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.USER_TAG"
}

### messenger.storage.UsersStorage.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.USER_TAG"
}

### messenger.storage.UsersStorage.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.USER_TAG"
}

### messenger.storage.UsersStorage.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.USER_TAG"
}

### messenger.storage.UsersStorage.UserEntityScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.storage.UsersStorage.UsersStorage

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

### messenger.storage.UsersStorage.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

### messenger.storage.UsersStorage._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### messenger.storage.UsersStorage.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### messenger.storage.UsersStorage.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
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

### messenger.storage.UsersStorage.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

### messenger.storage.UsersStorage.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.storage.UsersStorage.normalizeGroupId

- Kind: function
- Signature: (itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.storage.UsersStorage.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- messenger.storage.UsersStorage.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__getServerRev (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__onSyncCompleted (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__reset (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__setServerRev (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage.clear (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage.init (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage.nextRev (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — DECLARES_METHOD → messenger.storage.UsersStorage.RevCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.UsersStorage.USER_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.UsersStorage.USER_TAG — DECLARES_METHOD → messenger.storage.UsersStorage.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.storage.UsersStorage.USER_TAG — DECLARES_METHOD → messenger.storage.UsersStorage.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.storage.UsersStorage.USER_TAG — DECLARES_METHOD → messenger.storage.UsersStorage.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.storage.UsersStorage.USER_TAG — DECLARES_METHOD → messenger.storage.UsersStorage.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.storage.UsersStorage.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.UsersStorage.UserEntityScope — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.addUser (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.all (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.clear (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getCount (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getList (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getUser (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.reduce (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.removeTags (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.removeUser (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.setUser (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.UsersStorage.switch (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.storage.UsersStorage.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- messenger.storage.UsersStorage.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.UsersStorage — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.storage.UsersStorage — IMPORTS → logging (Runtime module namespace reference)
- messenger.storage.UsersStorage — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:37Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 55 relationships.
