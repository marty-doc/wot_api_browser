# messenger.proto.bw_chat2.UsersHandler runtime API

- Module: messenger.proto.bw_chat2.UsersHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:25Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.UsersHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "GAME_ONLINE_STATUS", 
    "LOG_WARNING", 
    "MessengerStorageDescriptor", 
    "SearchResultIterator", 
    "USER_TAG", 
    "UsersHandler", 
    "UsersStorage", 
    "_ACTIONS", 
    "absolute_import", 
    "bw2_provider", 
    "g_messengerEvents", 
    "limits", 
    "messageArgs"
  ]
}

### messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS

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

### messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.addBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS"
}

### messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.removeBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS"
}

### messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.update

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS"
}

### messenger.proto.bw_chat2.UsersHandler.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor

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

### messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor"
}

### messenger.proto.bw_chat2.UsersHandler.SearchResultIterator

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw_chat2.UsersHandler.USER_TAG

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

### messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.USER_TAG"
}

### messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.USER_TAG"
}

### messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.USER_TAG"
}

### messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.USER_TAG"
}

### messenger.proto.bw_chat2.UsersHandler.UsersHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "clear", 
    "findUsers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseDictHandler"
  ]
}

### messenger.proto.bw_chat2.UsersHandler.UsersHandler._onResponseFailure

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersHandler"
}

### messenger.proto.bw_chat2.UsersHandler.UsersHandler._onResponseSuccess

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersHandler"
}

### messenger.proto.bw_chat2.UsersHandler.UsersHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersHandler"
}

### messenger.proto.bw_chat2.UsersHandler.UsersHandler.findUsers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersHandler"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage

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

### messenger.proto.bw_chat2.UsersHandler.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

### messenger.proto.bw_chat2.UsersHandler.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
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

- messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersHandler._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersHandler.findUsers (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler — INHERITS → messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.all (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler — IMPORTS → messenger.proto.bw_chat2.limits (Runtime module namespace reference)
- messenger.proto.bw_chat2.UsersHandler — IMPORTS → messenger.proto.bw_chat2.provider (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:25Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 57 relationships.
