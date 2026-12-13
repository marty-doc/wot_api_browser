# messenger.ext.player_helpers runtime API

- Module: messenger.ext.player_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:05Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### messenger.ext.player_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "ClanInfo", 
    "CurrentLobbyUserEntity", 
    "CurrentPlayerHelper", 
    "IItemsCache", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "USER_TAG", 
    "UsersStorage", 
    "_CLAN_INFO_ABBREV_INDEX", 
    "_CLAN_INFO_ROLE_INDEX", 
    "_getInfo4AccountPlayer", 
    "_getInfo4AvatarPlayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getAvatarSessionID", 
    "getPlayerDatabaseID", 
    "getPlayerName", 
    "isCurrentPlayer", 
    "logging"
  ]
}

### messenger.ext.player_helpers.ClanInfo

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

### messenger.ext.player_helpers.ClanInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.ClanInfo"
}

### messenger.ext.player_helpers.ClanInfo.isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.ClanInfo"
}

### messenger.ext.player_helpers.ClanInfo.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.ClanInfo"
}

### messenger.ext.player_helpers.CurrentLobbyUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### messenger.ext.player_helpers.CurrentLobbyUserEntity.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentLobbyUserEntity"
}

### messenger.ext.player_helpers.CurrentLobbyUserEntity.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentLobbyUserEntity"
}

### messenger.ext.player_helpers.CurrentLobbyUserEntity.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentLobbyUserEntity"
}

### messenger.ext.player_helpers.CurrentLobbyUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentLobbyUserEntity"
}

### messenger.ext.player_helpers.CurrentPlayerHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_CurrentPlayerHelper__setAccountAttrs", 
    "_CurrentPlayerHelper__setClanInfo", 
    "clear", 
    "initCachedData", 
    "initPersonalAccount", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onAvatarShowGUI", 
    "onDisconnected", 
    "playerCtx", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.ext.player_helpers.CurrentPlayerHelper._CurrentPlayerHelper__setAccountAttrs

- Kind: method
- Signature: (self, accountAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

### messenger.ext.player_helpers.CurrentPlayerHelper._CurrentPlayerHelper__setClanInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

### messenger.ext.player_helpers.CurrentPlayerHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

### messenger.ext.player_helpers.CurrentPlayerHelper.initCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

### messenger.ext.player_helpers.CurrentPlayerHelper.initPersonalAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

### messenger.ext.player_helpers.CurrentPlayerHelper.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

### messenger.ext.player_helpers.CurrentPlayerHelper.onAvatarShowGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

### messenger.ext.player_helpers.CurrentPlayerHelper.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

### messenger.ext.player_helpers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### messenger.ext.player_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

### messenger.ext.player_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

### messenger.ext.player_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

### messenger.ext.player_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

### messenger.ext.player_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

### messenger.ext.player_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

### messenger.ext.player_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

### messenger.ext.player_helpers.MessengerStorageDescriptor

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

### messenger.ext.player_helpers.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.MessengerStorageDescriptor"
}

### messenger.ext.player_helpers.PlayerCtxStorage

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

### messenger.ext.player_helpers.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

### messenger.ext.player_helpers.USER_TAG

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

### messenger.ext.player_helpers.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.USER_TAG"
}

### messenger.ext.player_helpers.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.USER_TAG"
}

### messenger.ext.player_helpers.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.USER_TAG"
}

### messenger.ext.player_helpers.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.USER_TAG"
}

### messenger.ext.player_helpers.UsersStorage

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

### messenger.ext.player_helpers.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

### messenger.ext.player_helpers._CLAN_INFO_ABBREV_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.ext.player_helpers._CLAN_INFO_ROLE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.ext.player_helpers._getInfo4AccountPlayer

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.ext.player_helpers._getInfo4AvatarPlayer

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.ext.player_helpers._logger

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

### messenger.ext.player_helpers.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### messenger.ext.player_helpers.getAvatarSessionID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.ext.player_helpers.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.ext.player_helpers.getPlayerName

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.ext.player_helpers.isCurrentPlayer

- Kind: function
- Signature: (userID)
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

- messenger.ext.player_helpers.ClanInfo — DECLARES_METHOD → messenger.ext.player_helpers.ClanInfo.clear (Runtime class dictionary)
- messenger.ext.player_helpers.ClanInfo — DECLARES_METHOD → messenger.ext.player_helpers.ClanInfo.isInClan (Runtime class dictionary)
- messenger.ext.player_helpers.ClanInfo — DECLARES_METHOD → messenger.ext.player_helpers.ClanInfo.update (Runtime class dictionary)
- messenger.ext.player_helpers.ClanInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.player_helpers.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.ext.player_helpers.CurrentLobbyUserEntity.getGuiType (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.ext.player_helpers.CurrentLobbyUserEntity.getTags (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.ext.player_helpers.CurrentLobbyUserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.ext.player_helpers.CurrentLobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentLobbyUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.ext.player_helpers.CurrentPlayerHelper — DECLARES_METHOD → messenger.ext.player_helpers.CurrentPlayerHelper._CurrentPlayerHelper__setAccountAttrs (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper — DECLARES_METHOD → messenger.ext.player_helpers.CurrentPlayerHelper._CurrentPlayerHelper__setClanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper — DECLARES_METHOD → messenger.ext.player_helpers.CurrentPlayerHelper.clear (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper — DECLARES_METHOD → messenger.ext.player_helpers.CurrentPlayerHelper.initCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper — DECLARES_METHOD → messenger.ext.player_helpers.CurrentPlayerHelper.initPersonalAccount (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper — DECLARES_METHOD → messenger.ext.player_helpers.CurrentPlayerHelper.onAvatarBecomePlayer (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper — DECLARES_METHOD → messenger.ext.player_helpers.CurrentPlayerHelper.onAvatarShowGUI (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper — DECLARES_METHOD → messenger.ext.player_helpers.CurrentPlayerHelper.onDisconnected (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.player_helpers.IItemsCache — DECLARES_METHOD → messenger.ext.player_helpers.IItemsCache.fini (Runtime class dictionary)
- messenger.ext.player_helpers.IItemsCache — DECLARES_METHOD → messenger.ext.player_helpers.IItemsCache.init (Runtime class dictionary)
- messenger.ext.player_helpers.IItemsCache — DECLARES_METHOD → messenger.ext.player_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- messenger.ext.player_helpers.IItemsCache — DECLARES_METHOD → messenger.ext.player_helpers.IItemsCache.update (Runtime class dictionary)
- messenger.ext.player_helpers.IItemsCache — DECLARES_PROPERTY → messenger.ext.player_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- messenger.ext.player_helpers.IItemsCache — DECLARES_PROPERTY → messenger.ext.player_helpers.IItemsCache.items (Runtime property descriptor)
- messenger.ext.player_helpers.IItemsCache — DECLARES_PROPERTY → messenger.ext.player_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- messenger.ext.player_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- messenger.ext.player_helpers.MessengerStorageDescriptor — DECLARES_METHOD → messenger.ext.player_helpers.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.ext.player_helpers.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — DECLARES_METHOD → messenger.ext.player_helpers.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.ext.player_helpers.USER_TAG — DECLARES_METHOD → messenger.ext.player_helpers.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.ext.player_helpers.USER_TAG — DECLARES_METHOD → messenger.ext.player_helpers.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.ext.player_helpers.USER_TAG — DECLARES_METHOD → messenger.ext.player_helpers.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.ext.player_helpers.USER_TAG — DECLARES_METHOD → messenger.ext.player_helpers.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.ext.player_helpers.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.addUser (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.all (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.clear (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getCount (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getList (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getUser (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.reduce (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.removeTags (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.removeUser (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.setUser (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — DECLARES_METHOD → messenger.ext.player_helpers.UsersStorage.switch (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.ext.player_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.ext.player_helpers — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- messenger.ext.player_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.ext.player_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.ext.player_helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:05Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 89 relationships.
