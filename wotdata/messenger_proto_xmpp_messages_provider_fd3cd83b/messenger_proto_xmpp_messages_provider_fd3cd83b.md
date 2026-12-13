# messenger.proto.xmpp.messages.provider runtime API

- Module: messenger.proto.xmpp.messages.provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:34Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.messages.provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### messenger.proto.xmpp.messages.provider.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

### messenger.proto.xmpp.messages.provider.ChatProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider._getChannelsIterator

- Kind: method
- Signature: (self, msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider._removeChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider._repeatMessage

- Kind: method
- Signature: (self, channel, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider._searchChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.addMessage

- Kind: method
- Signature: (self, jid, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByJID

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByName

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.hasChannel

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.release

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.restore

- Kind: method
- Signature: (self, jid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.sendMessage

- Kind: method
- Signature: (self, jid, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.setUserAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ChatProvider.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

### messenger.proto.xmpp.messages.provider.ClientHolder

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

### messenger.proto.xmpp.messages.provider.ClientHolder._clearClient

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder"
}

### messenger.proto.xmpp.messages.provider.ClientHolder._client

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder"
}

### messenger.proto.xmpp.messages.provider.ClientHolder._setClient

- Kind: method
- Signature: (cls, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder"
}

### messenger.proto.xmpp.messages.provider.ClientHolder.client

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder"
}

### messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor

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

### messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage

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

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage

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

### messenger.proto.xmpp.messages.provider.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

### messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria"
}

### messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria"
}

### messenger.proto.xmpp.messages.provider.createChatBanError

- Kind: function
- Signature: (banInfo)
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

- 2026-12-13T12:34:34Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 92 relationships.
