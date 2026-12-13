# messenger.proto.bw.ChannelsManager runtime API

- Module: messenger.proto.bw.ChannelsManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:21Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### messenger.proto.bw.ChannelsManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_ACTIONS", 
    "CHAT_RESPONSES", 
    "CLIENT_LOG_AREA", 
    "ChannelLimitReachedError", 
    "ChannelNotFound", 
    "ChannelsManager", 
    "ChannelsStorage", 
    "ChatActionWrapper", 
    "ChatActionsListener", 
    "Event", 
    "IS_CHINA", 
    "LAZY_CHANNEL", 
    "LOG_DEBUG", 
    "MESSENGER_SCOPE", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "USER_ACTIVE_CHANNELS_LIMIT", 
    "USER_TAG", 
    "UsersStorage", 
    "absolute_import", 
    "entities", 
    "find_criteria", 
    "g_logOutput", 
    "g_messengerEvents", 
    "g_settings", 
    "getPlayerDatabaseID", 
    "limits", 
    "passCensor"
  ]
}

### messenger.proto.bw.ChannelsManager.CLIENT_LOG_AREA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### messenger.proto.bw.ChannelsManager.ChannelLimitReachedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.errors.I18nError"
  ]
}

### messenger.proto.bw.ChannelsManager.ChannelNotFound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.error"
  ]
}

### messenger.proto.bw.ChannelsManager.ChannelsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_ChannelsManager__makeMemberFromDict", 
    "_ChannelsManager__me_onUsersListReceived", 
    "_ChannelsManager__ms_onUserPreferencesUpdated", 
    "_ChannelsManager__onBroadcast", 
    "_ChannelsManager__onChannelDestroyed", 
    "_ChannelsManager__onChannelInfoUpdated", 
    "_ChannelsManager__onChannelNotExists", 
    "_ChannelsManager__onChatChannelCreated", 
    "_ChannelsManager__onCommandInCooldown", 
    "_ChannelsManager__onEnterChat", 
    "_ChannelsManager__onLeaveChat", 
    "_ChannelsManager__onMemberStatusUpdate", 
    "_ChannelsManager__onReceiveMembersDelta", 
    "_ChannelsManager__onRequestChannelMembers", 
    "_ChannelsManager__onRequestChannels", 
    "_ChannelsManager__onSelfEnterChat", 
    "_ChannelsManager__onSelfLeaveChat", 
    "_ChannelsManager__removeBattleChannels", 
    "addListeners", 
    "channelsStorage", 
    "clear", 
    "createChannel", 
    "exitFromChannel", 
    "exitFromLazyChannels", 
    "findChannels", 
    "joinToChannel", 
    "removeAllListeners", 
    "removeChannelFromClient", 
    "requestChannelMembers", 
    "sendCommand", 
    "sendMessage", 
    "setFiltersChain", 
    "switch", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__makeMemberFromDict

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__ms_onUserPreferencesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onBroadcast

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelDestroyed

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelInfoUpdated

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelNotExists

- Kind: method
- Signature: (self, _, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChatChannelCreated

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onCommandInCooldown

- Kind: method
- Signature: (self, actionResponse, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onEnterChat

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onLeaveChat

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onMemberStatusUpdate

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onReceiveMembersDelta

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onRequestChannelMembers

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onRequestChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onSelfEnterChat

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onSelfLeaveChat

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__removeBattleChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.createChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.exitFromChannel

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.exitFromLazyChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.findChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.joinToChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.removeAllListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.removeChannelFromClient

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.requestChannelMembers

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.sendCommand

- Kind: method
- Signature: (self, channelID, command, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.sendMessage

- Kind: method
- Signature: (self, channelID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.setFiltersChain

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsManager.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage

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

### messenger.proto.bw.ChannelsManager.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

### messenger.proto.bw.ChannelsManager.ChatActionWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.wrappers._ChatActionData"
  ]
}

### messenger.proto.bw.ChannelsManager.ChatActionsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addListener", 
    "handleChatActionFailureEvent", 
    "removeAllListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ChannelsManager.ChatActionsListener.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChatActionsListener"
}

### messenger.proto.bw.ChannelsManager.ChatActionsListener.handleChatActionFailureEvent

- Kind: method
- Signature: (self, actionResponse, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChatActionsListener"
}

### messenger.proto.bw.ChannelsManager.ChatActionsListener.removeAllListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChatActionsListener"
}

### messenger.proto.bw.ChannelsManager.ChatActionsListener.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChatActionsListener"
}

### messenger.proto.bw.ChannelsManager.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.proto.bw.ChannelsManager.LAZY_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ChannelsManager.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ChannelsManager.MESSENGER_SCOPE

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

### messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor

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

### messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor"
}

### messenger.proto.bw.ChannelsManager.PROTO_TYPE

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

### messenger.proto.bw.ChannelsManager.USER_ACTIVE_CHANNELS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw.ChannelsManager.USER_TAG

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

### messenger.proto.bw.ChannelsManager.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.USER_TAG"
}

### messenger.proto.bw.ChannelsManager.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.USER_TAG"
}

### messenger.proto.bw.ChannelsManager.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.USER_TAG"
}

### messenger.proto.bw.ChannelsManager.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.USER_TAG"
}

### messenger.proto.bw.ChannelsManager.UsersStorage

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

### messenger.proto.bw.ChannelsManager.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

### messenger.proto.bw.ChannelsManager.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.bw.ChannelsManager.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ChannelsManager.passCensor

- Kind: function
- Signature: (text)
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

- messenger.proto.bw.ChannelsManager.CLIENT_LOG_AREA — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChannelLimitReachedError — INHERITS → messenger.proto.bw.errors.I18nError (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChannelNotFound — INHERITS → messenger.error (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__makeMemberFromDict (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onBroadcast (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelDestroyed (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelInfoUpdated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelNotExists (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChatChannelCreated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onEnterChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onLeaveChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onMemberStatusUpdate (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onReceiveMembersDelta (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onRequestChannelMembers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onRequestChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onSelfEnterChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onSelfLeaveChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__removeBattleChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.clear (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.createChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.exitFromChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.exitFromLazyChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.findChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.joinToChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.removeChannelFromClient (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.requestChannelMembers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.sendCommand (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.sendMessage (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.setFiltersChain (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsManager.switch (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager — INHERITS → messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChatActionWrapper — INHERITS → messenger.proto.bw.wrappers._ChatActionData (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChatActionsListener — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.LAZY_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.USER_TAG — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.USER_TAG — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.USER_TAG — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.USER_TAG — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.all (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — DECLARES_METHOD → messenger.proto.bw.ChannelsManager.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.bw.ChannelsManager — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager — IMPORTS → Event (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager — IMPORTS → messenger.proto.bw.entities (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager — IMPORTS → messenger.proto.bw.find_criteria (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager — IMPORTS → messenger.proto.bw.limits (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:21Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 99 relationships.
