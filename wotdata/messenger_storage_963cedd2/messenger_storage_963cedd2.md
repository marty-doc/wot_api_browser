# messenger.storage runtime API

- Module: messenger.storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:36Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### messenger.storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ChannelsStorage", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "ShownMessagesStorage", 
    "StorageDecorator", 
    "StorageLocalCache", 
    "UsersStorage", 
    "absolute_import", 
    "descriptor", 
    "local_cache", 
    "shown_messages_storage"
  ]
}

### messenger.storage.ChannelsStorage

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

### messenger.storage.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ChannelsStorage"
}

### messenger.storage.MessengerStorageDescriptor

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

### messenger.storage.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.MessengerStorageDescriptor"
}

### messenger.storage.PlayerCtxStorage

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

### messenger.storage.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

### messenger.storage.ShownMessagesStorage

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

### messenger.storage.ShownMessagesStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

### messenger.storage.ShownMessagesStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

### messenger.storage.ShownMessagesStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

### messenger.storage.ShownMessagesStorage.getMessages

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

### messenger.storage.ShownMessagesStorage.setMessages

- Kind: method
- Signature: (self, channelID, messageIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

### messenger.storage.StorageDecorator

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

### messenger.storage.StorageDecorator._StorageDecorator__onRead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageDecorator"
}

### messenger.storage.StorageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageDecorator"
}

### messenger.storage.StorageDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageDecorator"
}

### messenger.storage.StorageDecorator.restoreFromCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageDecorator"
}

### messenger.storage.StorageDecorator.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageDecorator"
}

### messenger.storage.StorageLocalCache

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

### messenger.storage.StorageLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageLocalCache"
}

### messenger.storage.StorageLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageLocalCache"
}

### messenger.storage.StorageLocalCache.addRecord

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageLocalCache"
}

### messenger.storage.StorageLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageLocalCache"
}

### messenger.storage.StorageLocalCache.popRecord

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.StorageLocalCache"
}

### messenger.storage.UsersStorage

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

### messenger.storage.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

### messenger.storage.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.UsersStorage"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.all (Runtime class dictionary)
- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.clear (Runtime class dictionary)
- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.storage.ChannelsStorage — DECLARES_METHOD → messenger.storage.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.MessengerStorageDescriptor — DECLARES_METHOD → messenger.storage.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.storage.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — DECLARES_METHOD → messenger.storage.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.ShownMessagesStorage._getCachedData (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.ShownMessagesStorage._setCachedData (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.ShownMessagesStorage.clear (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.ShownMessagesStorage.getMessages (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage — DECLARES_METHOD → messenger.storage.ShownMessagesStorage.setMessages (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.StorageDecorator — DECLARES_METHOD → messenger.storage.StorageDecorator._StorageDecorator__onRead (Runtime class dictionary)
- messenger.storage.StorageDecorator — DECLARES_METHOD → messenger.storage.StorageDecorator.clear (Runtime class dictionary)
- messenger.storage.StorageDecorator — DECLARES_METHOD → messenger.storage.StorageDecorator.init (Runtime class dictionary)
- messenger.storage.StorageDecorator — DECLARES_METHOD → messenger.storage.StorageDecorator.restoreFromCache (Runtime class dictionary)
- messenger.storage.StorageDecorator — DECLARES_METHOD → messenger.storage.StorageDecorator.switch (Runtime class dictionary)
- messenger.storage.StorageDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.StorageLocalCache — DECLARES_METHOD → messenger.storage.StorageLocalCache._getCache (Runtime class dictionary)
- messenger.storage.StorageLocalCache — DECLARES_METHOD → messenger.storage.StorageLocalCache._setCache (Runtime class dictionary)
- messenger.storage.StorageLocalCache — DECLARES_METHOD → messenger.storage.StorageLocalCache.addRecord (Runtime class dictionary)
- messenger.storage.StorageLocalCache — DECLARES_METHOD → messenger.storage.StorageLocalCache.clear (Runtime class dictionary)
- messenger.storage.StorageLocalCache — DECLARES_METHOD → messenger.storage.StorageLocalCache.popRecord (Runtime class dictionary)
- messenger.storage.StorageLocalCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.addUser (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.all (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.clear (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getCount (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getGroups (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getList (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getUser (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.reduce (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.removeTags (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.removeUser (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.setUser (Runtime class dictionary)
- messenger.storage.UsersStorage — DECLARES_METHOD → messenger.storage.UsersStorage.switch (Runtime class dictionary)
- messenger.storage.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.storage — IMPORTS → messenger.storage.descriptor (Runtime module namespace reference)
- messenger.storage — IMPORTS → messenger.storage.local_cache (Runtime module namespace reference)
- messenger.storage — IMPORTS → messenger.storage.shown_messages_storage (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:36Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 84 relationships.
