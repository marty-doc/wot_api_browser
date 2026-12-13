# gui.shared.view_helpers.UsersInfoHelper runtime API

- Module: gui.shared.view_helpers.UsersInfoHelper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:51Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### gui.shared.view_helpers.UsersInfoHelper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Event", 
    "IGR_TYPE", 
    "ILobbyContext", 
    "LOG_DEBUG", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "SharedUserEntity", 
    "USER_GUI_TYPE", 
    "USER_TAG", 
    "UserEntityScope", 
    "UsersInfoController", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "g_settings", 
    "logging", 
    "proto_getter", 
    "shared_fmts"
  ]
}

### gui.shared.view_helpers.UsersInfoHelper.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.shared.view_helpers.UsersInfoHelper.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.Event"
}

### gui.shared.view_helpers.UsersInfoHelper.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.ILobbyContext"
}

### gui.shared.view_helpers.UsersInfoHelper.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor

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

### gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor"
}

### gui.shared.view_helpers.UsersInfoHelper.PROTO_TYPE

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

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity"
}

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity"
}

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity"
}

### gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity"
}

### gui.shared.view_helpers.UsersInfoHelper.USER_GUI_TYPE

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

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG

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

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.USER_TAG"
}

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.USER_TAG"
}

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.USER_TAG"
}

### gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.USER_TAG"
}

### gui.shared.view_helpers.UsersInfoHelper.UserEntityScope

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

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getGlobalRatings", 
    "_getHandlerByRequestType", 
    "_getNicknames", 
    "_getRequestTimeOut", 
    "fini", 
    "proto", 
    "requestGlobalRatings", 
    "requestNicknames", 
    "usersStorage"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getGlobalRatings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getNicknames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.requestGlobalRatings

- Kind: method
- Signature: (self, accountDbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.requestNicknames

- Kind: method
- Signature: (self, accountDbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoController"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.buildGuiUserData

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.fini

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getContact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserData

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserDataWithStatus

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserClanAbbrev

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserRating

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserRegionCode

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserTags

- Kind: method
- Signature: (self, userID, igrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserClanAbbrevsReceived

- Kind: method
- Signature: (self, abbrevs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserRatingsReceived

- Kind: method
- Signature: (self, ratings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.syncUsersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage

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

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.UsersStorage"
}

### gui.shared.view_helpers.UsersInfoHelper._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.view_helpers.UsersInfoHelper.defaultdict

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

### gui.shared.view_helpers.UsersInfoHelper.proto_getter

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

### gui.shared.view_helpers.UsersInfoHelper.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper.proto_getter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.view_helpers.UsersInfoHelper.Event — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.Event.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.update (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_PROPERTY → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — DECLARES_PROPERTY → gui.shared.view_helpers.UsersInfoHelper.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.view_helpers.UsersInfoHelper.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.getGOS (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.isOnline (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity.update (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.SharedUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.USER_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.UserEntityScope — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getGlobalRatings (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getHandlerByRequestType (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getNicknames (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoController._getRequestTimeOut (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.fini (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.requestGlobalRatings (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoController.requestNicknames (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoController — INHERITS → gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.fini (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage._getCachedData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage._setCachedData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.addUser (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.all (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getCount (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getList (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getUser (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isClanMember (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.reduce (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.removeTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.removeUser (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.setUser (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.UsersStorage.switch (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper.proto_getter — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.proto_getter.get (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.view_helpers.UsersInfoHelper — IMPORTS → gui.shared.formatters (Runtime module namespace reference)
- gui.shared.view_helpers.UsersInfoHelper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.view_helpers.UsersInfoHelper — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:51Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 115 relationships.
