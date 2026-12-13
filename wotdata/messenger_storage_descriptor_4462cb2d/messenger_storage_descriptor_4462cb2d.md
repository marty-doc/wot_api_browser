# messenger.storage.descriptor runtime API

- Module: messenger.storage.descriptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:37Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### messenger.storage.descriptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ChannelsStorage", 
    "Generic", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "ShownMessagesStorage", 
    "StorageDecorator", 
    "StorageLocalCache", 
    "UsersStorage", 
    "_STORAGE", 
    "_StorageType", 
    "absolute_import", 
    "error", 
    "getPlayerDatabaseID", 
    "getPlayerName", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### messenger.storage.descriptor.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### messenger.storage.descriptor.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

### messenger.storage.descriptor.Generic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.storage.descriptor.MessengerStorageDescriptor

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

### messenger.storage.descriptor.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.MessengerStorageDescriptor"
}

### messenger.storage.descriptor.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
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

### messenger.storage.descriptor.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

### messenger.storage.descriptor.ShownMessagesStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ShownMessagesStorage__channelShownMessageIDs", 
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "getMessages", 
    "setMessages"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.storage.descriptor.ShownMessagesStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

### messenger.storage.descriptor.ShownMessagesStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

### messenger.storage.descriptor.ShownMessagesStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

### messenger.storage.descriptor.ShownMessagesStorage.getMessages

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

### messenger.storage.descriptor.ShownMessagesStorage.setMessages

- Kind: method
- Signature: (self, channelID, messageIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

### messenger.storage.descriptor.StorageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_StorageDecorator__onRead", 
    "clear", 
    "init", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.storage.descriptor.StorageDecorator._StorageDecorator__onRead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

### messenger.storage.descriptor.StorageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

### messenger.storage.descriptor.StorageDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

### messenger.storage.descriptor.StorageDecorator.restoreFromCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

### messenger.storage.descriptor.StorageDecorator.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

### messenger.storage.descriptor.StorageLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_cache", 
    "_getCache", 
    "_setCache", 
    "addRecord", 
    "clear", 
    "popRecord"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### messenger.storage.descriptor.StorageLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

### messenger.storage.descriptor.StorageLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

### messenger.storage.descriptor.StorageLocalCache.addRecord

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

### messenger.storage.descriptor.StorageLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

### messenger.storage.descriptor.StorageLocalCache.popRecord

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

### messenger.storage.descriptor.UsersStorage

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

### messenger.storage.descriptor.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

### messenger.storage.descriptor.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### messenger.storage.descriptor.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.storage.descriptor.getPlayerName

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.storage.descriptor.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.storage.descriptor.viewvalues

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

- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage.all (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage.clear (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — DECLARES_METHOD → messenger.storage.descriptor.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.descriptor.Generic — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.descriptor.MessengerStorageDescriptor — DECLARES_METHOD → messenger.storage.descriptor.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.storage.descriptor.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.descriptor.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.descriptor.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.descriptor.ShownMessagesStorage._getCachedData (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.descriptor.ShownMessagesStorage._setCachedData (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.descriptor.ShownMessagesStorage.clear (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.descriptor.ShownMessagesStorage.getMessages (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.descriptor.ShownMessagesStorage.setMessages (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.descriptor.StorageDecorator — DECLARES_METHOD → messenger.storage.descriptor.StorageDecorator._StorageDecorator__onRead (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator — DECLARES_METHOD → messenger.storage.descriptor.StorageDecorator.clear (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator — DECLARES_METHOD → messenger.storage.descriptor.StorageDecorator.init (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator — DECLARES_METHOD → messenger.storage.descriptor.StorageDecorator.restoreFromCache (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator — DECLARES_METHOD → messenger.storage.descriptor.StorageDecorator.switch (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.descriptor.StorageLocalCache — DECLARES_METHOD → messenger.storage.descriptor.StorageLocalCache._getCache (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache — DECLARES_METHOD → messenger.storage.descriptor.StorageLocalCache._setCache (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache — DECLARES_METHOD → messenger.storage.descriptor.StorageLocalCache.addRecord (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache — DECLARES_METHOD → messenger.storage.descriptor.StorageLocalCache.clear (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache — DECLARES_METHOD → messenger.storage.descriptor.StorageLocalCache.popRecord (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.addUser (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.all (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.clear (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getCount (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getList (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getUser (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.reduce (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.removeTags (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.removeUser (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.setUser (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — DECLARES_METHOD → messenger.storage.descriptor.UsersStorage.switch (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.storage.descriptor.error — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- messenger.storage.descriptor — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:37Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 84 relationships.
