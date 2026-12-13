# messenger.proto.xmpp.xmpp_clan_listener runtime API

- Module: messenger.proto.xmpp.xmpp_clan_listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:35Z
- Symbols: 125
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.xmpp_clan_listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "ChannelsStorage", 
    "ClanInfo", 
    "ClientHolder", 
    "GAME_ONLINE_STATUS", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "PlayerCtxStorage", 
    "USER_TAG", 
    "UsersStorage", 
    "XMPPUserEntity", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XmppClanChannelCriteria", 
    "XmppClanListener", 
    "absolute_import", 
    "entities", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_settings", 
    "getPlayerDatabaseID", 
    "viewitems"
  ]
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage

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

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.ClanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClanInfo"
}

### messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClanInfo"
}

### messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClanInfo"
}

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._clearClient

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClientHolder"
}

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._client

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClientHolder"
}

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._setClient

- Kind: method
- Signature: (cls, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClientHolder"
}

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder.client

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClientHolder"
}

### messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.addBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS"
}

### messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.removeBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS"
}

### messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.update

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS"
}

### messenger.proto.xmpp.xmpp_clan_listener.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_clan_listener.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor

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

### messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor"
}

### messenger.proto.xmpp.xmpp_clan_listener.PROTO_TYPE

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

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage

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

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG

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

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.USER_TAG"
}

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.USER_TAG"
}

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.USER_TAG"
}

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.USER_TAG"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage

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

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_gos", 
    "_item", 
    "clear", 
    "getClientInfo", 
    "getGOS", 
    "getGroups", 
    "getItem", 
    "getItemType", 
    "getJID", 
    "getPersistentState", 
    "getProtoType", 
    "getResourceID", 
    "getSubscription", 
    "getTags", 
    "isOnline", 
    "removeTags", 
    "setPersistentState", 
    "setSharedProps", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getPersistentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getResourceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.removeTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.setPersistentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.setSharedProps

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

### messenger.proto.xmpp.xmpp_clan_listener.XMPP_MUC_CHANNEL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_XmppClanListener__addClanChannelToStorage", 
    "_XmppClanListener__ce_onChannelDestroyed", 
    "_XmppClanListener__ce_onChannelInited", 
    "_XmppClanListener__ce_onMembersListChanged", 
    "_XmppClanListener__channelCriteria", 
    "_XmppClanListener__checkForJoin", 
    "_XmppClanListener__checkForLeave", 
    "_XmppClanListener__clanAbbrev", 
    "_XmppClanListener__clanChannel", 
    "_XmppClanListener__clanDBID", 
    "_XmppClanListener__initClanChannel", 
    "_XmppClanListener__onPluginConnected", 
    "_XmppClanListener__pc_onClanInfoChanged", 
    "_XmppClanListener__pe_onClanMembersListChanged", 
    "_XmppClanListener__refreshClanMembers", 
    "_XmppClanListener__removeClanChannel", 
    "channelsStorage", 
    "clear", 
    "playerCtx", 
    "registerHandlers", 
    "unregisterHandlers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__addClanChannelToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onChannelDestroyed

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onChannelInited

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__checkForJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__checkForLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__initClanChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__onPluginConnected

- Kind: method
- Signature: (self, proto)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__pc_onClanInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__pe_onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__refreshClanMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__removeClanChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

### messenger.proto.xmpp.xmpp_clan_listener.g_playerEvents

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

### messenger.proto.xmpp.xmpp_clan_listener.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_clan_listener.viewitems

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

- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.ClanInfo — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClanInfo — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClanInfo — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClanInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getItem (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getJID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getProtoType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getResourceID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getSubscription (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.XMPP_MUC_CHANNEL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__addClanChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onChannelInited (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onMembersListChanged (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__checkForJoin (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__checkForLeave (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__initClanChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__onPluginConnected (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__pc_onClanInfoChanged (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__pe_onClanMembersListChanged (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__refreshClanMembers (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__removeClanChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- messenger.proto.xmpp.xmpp_clan_listener — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.xmpp.xmpp_clan_listener — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:35Z | runtime_introspection | Read-only REPL inventory: 125 symbols and 122 relationships.
