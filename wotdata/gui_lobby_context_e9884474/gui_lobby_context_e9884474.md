# gui.lobby_context runtime API

- Module: gui.lobby_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:19Z
- Symbols: 322
- Resources: 0

## Runtime symbols

### gui.lobby_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "CURRENT_REALM", 
    "EventManager", 
    "IConnectionManager", 
    "IItemsCache", 
    "ILobbyContext", 
    "Int32IDGenerator", 
    "LOG_ERROR", 
    "LOG_NOTE", 
    "LobbyContext", 
    "LobbyContextChangeListener", 
    "MISC_GUI_SETTINGS", 
    "SafeEvent", 
    "ServerSettings", 
    "_switchAudioState", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_preDefinedHosts", 
    "isRoamingEnabled", 
    "setSpatialAudioEnabled", 
    "viewitems"
  ]
}

### gui.lobby_context.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lobby_context.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_context.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.EventManager"
}

### gui.lobby_context.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.EventManager"
}

### gui.lobby_context.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.EventManager"
}

### gui.lobby_context.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_context.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

### gui.lobby_context.IItemsCache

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

### gui.lobby_context.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IItemsCache"
}

### gui.lobby_context.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IItemsCache"
}

### gui.lobby_context.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IItemsCache"
}

### gui.lobby_context.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IItemsCache"
}

### gui.lobby_context.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IItemsCache"
}

### gui.lobby_context.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IItemsCache"
}

### gui.lobby_context.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IItemsCache"
}

### gui.lobby_context.ILobbyContext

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

### gui.lobby_context.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

### gui.lobby_context.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_context.Int32IDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.Int32IDGenerator"
}

### gui.lobby_context.Int32IDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.Int32IDGenerator"
}

### gui.lobby_context.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_context.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_context.LobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_LobbyContext__notifyToUpdate", 
    "_isSkipPeripheryChecking", 
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "connectionMgr", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getEpicBattlesCount", 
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
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "skeletons.gui.lobby_context.ILobbyContext"
  ]
}

### gui.lobby_context.LobbyContext._LobbyContext__notifyToUpdate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext._isSkipPeripheryChecking

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getEpicBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.isFightButtonPressPossible

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.isHeaderNavigationPossible

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.isPeripheryAvailable

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.isPlatoonCreationPossible

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext"
}

### gui.lobby_context.LobbyContextChangeListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyContextChangeListener__notifiers", 
    "_LobbyContextChangeListener__proxy", 
    "addNotifier", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_context.LobbyContextChangeListener.addNotifier

- Kind: method
- Signature: (self, notifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContextChangeListener"
}

### gui.lobby_context.LobbyContextChangeListener.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContextChangeListener"
}

### gui.lobby_context.MISC_GUI_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lobby_context.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### gui.lobby_context.ServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 201, 
  "attribute_names": [
    "_ServerSettings__getGlobalSetting", 
    "_ServerSettings__updateABFeatureTestConfig", 
    "_ServerSettings__updateAdvancedAchievementsConfig", 
    "_ServerSettings__updateBattleMatters", 
    "_ServerSettings__updateBattleRoyale", 
    "_ServerSettings__updateBlueprints", 
    "_ServerSettings__updateBlueprintsConvertSaleConfig", 
    "_ServerSettings__updateClanProfile", 
    "_ServerSettings__updateCollectionsConfig", 
    "_ServerSettings__updateEULA", 
    "_ServerSettings__updateEasyTankEquipConfig", 
    "_ServerSettings__updateEpic", 
    "_ServerSettings__updateEventBattles", 
    "_ServerSettings__updateExchangeRates", 
    "_ServerSettings__updateGiftSystemConfig", 
    "_ServerSettings__updateIngameTournamentConfig", 
    "_ServerSettings__updateLimitedUIConfig", 
    "_ServerSettings__updateLiveOpsWebEventsConfig", 
    "_ServerSettings__updateLootBoxSystemConfig", 
    "_ServerSettings__updateLootBoxesTooltipConfig", 
    "_ServerSettings__updateMapbox", 
    "_ServerSettings__updatePeripheryRoutingConfig", 
    "_ServerSettings__updatePersonalReserves", 
    "_ServerSettings__updatePlayLimitsConfig", 
    "_ServerSettings__updatePreBattleHighlightsConfig", 
    "_ServerSettings__updatePreModerationConfig", 
    "_ServerSettings__updatePrestigeMilestonesConfig", 
    "_ServerSettings__updateProgressiveReward", 
    "_ServerSettings__updateRanked", 
    "_ServerSettings__updateReactiveCommunicationConfig", 
    "_ServerSettings__updateReferralProgramConfig", 
    "_ServerSettings__updateSeniorityAwards", 
    "_ServerSettings__updateShop", 
    "_ServerSettings__updateSquadBonus", 
    "_ServerSettings__updateSteamShadeConfig", 
    "_ServerSettings__updateTournamentsConfig", 
    "_ServerSettings__updateUILogging", 
    "_ServerSettings__updateUnitAssemblerConfig", 
    "_ServerSettings__updateVehiclePostProgressionConfig", 
    "_ServerSettings__updateW2GTConfig", 
    "_ServerSettings__updateWgcg", 
    "_ServerSettings__updateWgnp", 
    "_ServerSettings__updateWinbackConfig", 
    "abFeatureTestConfig", 
    "advancedAchievementsConfig", 
    "battleMattersConfig", 
    "battleRoyale", 
    "blueprintsConfig", 
    "bwHallOfFame", 
    "challengesConfig", 
    "clanProfile", 
    "clear", 
    "collectionsConfig", 
    "eSportCurrentSeason", 
    "elenUpdateInterval", 
    "epicBattles", 
    "epicMetaGame", 
    "eula", 
    "eventBattlesConfig", 
    "exchangeRates", 
    "fileServer", 
    "frontline", 
    "getAchievements20GeneralConfig", 
    "getActiveTestConfirmationConfig", 
    "getAdditionalBonusConfig", 
    "getBattlePassConfig", 
    "getBlueprintsConvertSaleConfig", 
    "getClansConfig", 
    "getConfigModel", 
    "getCrystalRewardConfig", 
    "getCustomizationQuestsConfig", 
    "getDailyQuestConfig", 
    "getDisabledPMOperations", 
    "getDisabledPersonalMissions", 
    "getDogTagsConfig", 
    "getEasyTankEquip", 
    "getHeroVehicles", 
    "getLootBoxConfig", 
    "getLootBoxSystemConfig", 
    "getLootBoxesTooltipConfig", 
    "getMagneticAutoAimConfig", 
    "getMarathonConfig", 
    "getMiscGUISettings", 
    "getOptionalDevicesUsageConfig", 
    "getPetSystemConfig", 
    "getPiggyBankConfig", 
    "getPreferredMapsConfig", 
    "getPremQuestsConfig", 
    "getPremiumCreditsBonus", 
    "getPremiumXPBonus", 
    "getProgressiveRewardConfig", 
    "getRandomBattleLevelsForDemonstrator", 
    "getRandomMapsForDemonstrator", 
    "getReactiveCommunicationConfig", 
    "getSeniorityAwardsConfig", 
    "getSettings", 
    "getSquadRestrictions", 
    "getTradeInConfig", 
    "giftSystemConfig", 
    "ingameTournamentConfig", 
    "isAnonymizerEnabled", 
    "isAutoSellCheckBoxEnabled", 
    "isBattleBoostersEnabled", 
    "isBattleNotifierEnabled", 
    "isBlueprintDataChangedInDiff", 
    "isChatEnabled", 
    "isCollectorVehicleEnabled", 
    "isCommandBattleEnabled", 
    "isCrewBooksPurchaseEnabled", 
    "isCrewBooksSaleEnabled", 
    "isCustomizationEnabled", 
    "isDogTagComponentUnlockingEnabled", 
    "isDogTagCustomizationScreenEnabled", 
    "isDogTagEnabled", 
    "isDogTagInBattleEnabled", 
    "isDogTagInPostBattleEnabled", 
    "isDogTagsBattleMarkerEnabled", 
    "isElenEnabled", 
    "isEpicBattleEnabled", 
    "isEpicRandomAchievementsEnabled", 
    "isEpicRandomEnabled", 
    "isEpicRandomMarkOfMasteryEnabled", 
    "isEpicRandomMarksOnGunEnabled", 
    "isFieldPostEnabled", 
    "isGlobalMapEnabled", 
    "isHangarGeneralChatEnabled", 
    "isHofEnabled", 
    "isJunkCrewConversionEnabled", 
    "isLeaguesEnabled", 
    "isLegacyModeSelectorEnabled", 
    "isLinkWithHoFEnabled", 
    "isLootBoxEnabled", 
    "isLootBoxesEnabled", 
    "isManualEnabled", 
    "isMapsTrainingEnabled", 
    "isMentoringLicenseEnabled", 
    "isNationChangeEnabled", 
    "isOffersEnabled", 
    "isPMBattleProgressEnabled", 
    "isPersonalMissionsEnabled", 
    "isPhysicsSoundEnabled", 
    "isPlayerSubscriptionsEnabled", 
    "isPlayerSubscriptionsEntrypointHidden", 
    "isPreferredMapsEnabled", 
    "isPremiumInPostBattleEnabled", 
    "isPromoLoggingEnabled", 
    "isReferralProgramEnabled", 
    "isSandboxEnabled", 
    "isSessionStatsEnabled", 
    "isShopDataChangedInDiff", 
    "isSkillComponentsEnabled", 
    "isStorageEnabled", 
    "isStrongholdsEnabled", 
    "isTankmanRestoreEnabled", 
    "isTelecomRentalsEnabled", 
    "isTournamentEnabled", 
    "isTrainingBattleEnabled", 
    "isTrophyDevicesEnabled", 
    "isVehicleComparingEnabled", 
    "isVehicleRestoreEnabled", 
    "isWTREnabled", 
    "limitedUIConfig", 
    "liveOpsWebEventsConfig", 
    "lootBoxesTooltipConfig", 
    "mapbox", 
    "pbhConfig", 
    "peripheryRoutingConfig", 
    "personalReservesConfig", 
    "playLimitsConfig", 
    "preModerationConfig", 
    "prestigeConfig", 
    "prestigeMilestonesConfig", 
    "productCatalog", 
    "rankedBattles", 
    "recertificationFormState", 
    "referralProgramConfig", 
    "regionals", 
    "rewardBookId", 
    "roaming", 
    "set", 
    "shop", 
    "spgRedesignFeatures", 
    "squadPremiumBonus", 
    "steamShadeConfig", 
    "stronghold", 
    "telecomConfig", 
    "tournament", 
    "uiLogging", 
    "unitAssemblerConfig", 
    "update", 
    "vehiclePostProgression", 
    "w2gtConfig", 
    "wgcg", 
    "wgnp", 
    "winbackConfig", 
    "xppToConvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_context.ServerSettings._ServerSettings__getGlobalSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateABFeatureTestConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateBattleMatters

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateBattleRoyale

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateBlueprints

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateClanProfile

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateCollectionsConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateEULA

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateEasyTankEquipConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateEpic

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateEventBattles

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateExchangeRates

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateGiftSystemConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateIngameTournamentConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateLimitedUIConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxSystemConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateMapbox

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePeripheryRoutingConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePersonalReserves

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePlayLimitsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePreModerationConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateProgressiveReward

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateRanked

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateReactiveCommunicationConfig

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateReferralProgramConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateSeniorityAwards

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateShop

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateSquadBonus

- Kind: method
- Signature: (self, sourceSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateSteamShadeConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateTournamentsConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateUILogging

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateUnitAssemblerConfig

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateW2GTConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateWgcg

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateWgnp

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings._ServerSettings__updateWinbackConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.abFeatureTestConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.advancedAchievementsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.battleMattersConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.battleRoyale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.blueprintsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.bwHallOfFame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.challengesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.clanProfile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.collectionsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.eSportCurrentSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.elenUpdateInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.epicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.epicMetaGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.eula

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.eventBattlesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.exchangeRates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.fileServer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.frontline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getAchievements20GeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getActiveTestConfirmationConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getAdditionalBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getBattlePassConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getBlueprintsConvertSaleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getClansConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getConfigModel

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getCrystalRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getCustomizationQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getDailyQuestConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getDisabledPMOperations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getDisabledPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getDogTagsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getEasyTankEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getHeroVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getLootBoxConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getLootBoxSystemConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getLootBoxesTooltipConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getMagneticAutoAimConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getMarathonConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getMiscGUISettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getOptionalDevicesUsageConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getPetSystemConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getPiggyBankConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getPreferredMapsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getPremQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getPremiumCreditsBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getPremiumXPBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getProgressiveRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getRandomBattleLevelsForDemonstrator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getRandomMapsForDemonstrator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getReactiveCommunicationConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getSeniorityAwardsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.getTradeInConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.giftSystemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.ingameTournamentConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isAnonymizerEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isAutoSellCheckBoxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isBattleBoostersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isBattleNotifierEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isBlueprintDataChangedInDiff

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isCollectorVehicleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isCommandBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isCrewBooksPurchaseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isCrewBooksSaleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isDogTagComponentUnlockingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isDogTagCustomizationScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isDogTagEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isDogTagInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isDogTagInPostBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isDogTagsBattleMarkerEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isElenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isEpicBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isEpicRandomAchievementsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isEpicRandomEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isEpicRandomMarkOfMasteryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isEpicRandomMarksOnGunEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isFieldPostEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isGlobalMapEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isHangarGeneralChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isHofEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isJunkCrewConversionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isLeaguesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isLegacyModeSelectorEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isLinkWithHoFEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isLootBoxEnabled

- Kind: method
- Signature: (self, boxId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isLootBoxesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isManualEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isMapsTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isMentoringLicenseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isNationChangeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isOffersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isPMBattleProgressEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isPersonalMissionsEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isPhysicsSoundEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isPlayerSubscriptionsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isPlayerSubscriptionsEntrypointHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isPreferredMapsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isPremiumInPostBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isPromoLoggingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isReferralProgramEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isSandboxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isSessionStatsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isShopDataChangedInDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isSkillComponentsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isStorageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isStrongholdsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isTankmanRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isTournamentEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isTrainingBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isTrophyDevicesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isVehicleComparingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isVehicleRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isWTREnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.limitedUIConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.liveOpsWebEventsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.mapbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.pbhConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.peripheryRoutingConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.personalReservesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.playLimitsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.preModerationConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.prestigeConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.prestigeMilestonesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.productCatalog

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.rankedBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.recertificationFormState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.referralProgramConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.regionals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.rewardBookId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.roaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.set

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.shop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.spgRedesignFeatures

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.squadPremiumBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.steamShadeConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.stronghold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.telecomConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.tournament

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.uiLogging

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.unitAssemblerConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.vehiclePostProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.w2gtConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.wgcg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.wgnp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.xppToConvert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context._switchAudioState

- Kind: function
- Signature: (miscGuiSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_context.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_context.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_context.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### gui.lobby_context.isRoamingEnabled

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_context.setSpatialAudioEnabled

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setSpatialAudioEnabled(arg0: bool) -> None


Attributes JSON:
{
  "callable": true
}

### gui.lobby_context.viewitems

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

- gui.lobby_context.EventManager — DECLARES_METHOD → gui.lobby_context.EventManager.clear (Runtime class dictionary)
- gui.lobby_context.EventManager — DECLARES_METHOD → gui.lobby_context.EventManager.register (Runtime class dictionary)
- gui.lobby_context.EventManager — DECLARES_PROPERTY → gui.lobby_context.EventManager.hasAnyListener (Runtime property descriptor)
- gui.lobby_context.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.disconnect (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.isConnected (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_METHOD → gui.lobby_context.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.areaID (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.databaseID (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.loginName (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — DECLARES_PROPERTY → gui.lobby_context.IConnectionManager.url (Runtime property descriptor)
- gui.lobby_context.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_context.IItemsCache — DECLARES_METHOD → gui.lobby_context.IItemsCache.fini (Runtime class dictionary)
- gui.lobby_context.IItemsCache — DECLARES_METHOD → gui.lobby_context.IItemsCache.init (Runtime class dictionary)
- gui.lobby_context.IItemsCache — DECLARES_METHOD → gui.lobby_context.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.lobby_context.IItemsCache — DECLARES_METHOD → gui.lobby_context.IItemsCache.update (Runtime class dictionary)
- gui.lobby_context.IItemsCache — DECLARES_PROPERTY → gui.lobby_context.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.lobby_context.IItemsCache — DECLARES_PROPERTY → gui.lobby_context.IItemsCache.items (Runtime property descriptor)
- gui.lobby_context.IItemsCache — DECLARES_PROPERTY → gui.lobby_context.IItemsCache.waitForSync (Runtime property descriptor)
- gui.lobby_context.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.clear (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.update (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_METHOD → gui.lobby_context.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.lobby_context.ILobbyContext — DECLARES_PROPERTY → gui.lobby_context.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.lobby_context.ILobbyContext — DECLARES_PROPERTY → gui.lobby_context.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.lobby_context.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_context.Int32IDGenerator — DECLARES_METHOD → gui.lobby_context.Int32IDGenerator.next (Runtime class dictionary)
- gui.lobby_context.Int32IDGenerator — DECLARES_PROPERTY → gui.lobby_context.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.lobby_context.Int32IDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_context.LobbyContextChangeListener — DECLARES_METHOD → gui.lobby_context.LobbyContextChangeListener.addNotifier (Runtime class dictionary)
- gui.lobby_context.LobbyContextChangeListener — DECLARES_METHOD → gui.lobby_context.LobbyContextChangeListener.update (Runtime class dictionary)
- gui.lobby_context.LobbyContextChangeListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext._LobbyContext__notifyToUpdate (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext._isSkipPeripheryChecking (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.clear (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getBattlesCount (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getCredentials (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getEpicBattlesCount (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getGuiCtx (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getPeripheryName (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getRegionCode (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.getServerSettings (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.isAccountComplete (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.setAccountComplete (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.setCredentials (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.setServerSettings (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.update (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_METHOD → gui.lobby_context.LobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.lobby_context.LobbyContext — DECLARES_PROPERTY → gui.lobby_context.LobbyContext.collectUiStats (Runtime property descriptor)
- gui.lobby_context.LobbyContext — DECLARES_PROPERTY → gui.lobby_context.LobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.lobby_context.LobbyContext — INHERITS → skeletons.gui.lobby_context.ILobbyContext (Runtime class __bases__)
- gui.lobby_context.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__getGlobalSetting (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateABFeatureTestConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateBattleMatters (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateBattleRoyale (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateBlueprints (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateClanProfile (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateCollectionsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateEULA (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateEasyTankEquipConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateEpic (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateEventBattles (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateExchangeRates (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateGiftSystemConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateIngameTournamentConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateLimitedUIConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxSystemConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateMapbox (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updatePeripheryRoutingConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updatePersonalReserves (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updatePlayLimitsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updatePreModerationConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateProgressiveReward (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateRanked (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateReactiveCommunicationConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateReferralProgramConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateSeniorityAwards (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateShop (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateSquadBonus (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateSteamShadeConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateTournamentsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateUILogging (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateUnitAssemblerConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateW2GTConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateWgcg (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateWgnp (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings._ServerSettings__updateWinbackConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.clear (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.elenUpdateInterval (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getAchievements20GeneralConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getActiveTestConfirmationConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getAdditionalBonusConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getBattlePassConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getBlueprintsConvertSaleConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getClansConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getConfigModel (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getCrystalRewardConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getCustomizationQuestsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getDailyQuestConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getDisabledPMOperations (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getDisabledPersonalMissions (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getDogTagsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getEasyTankEquip (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getHeroVehicles (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getLootBoxConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getLootBoxSystemConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getLootBoxesTooltipConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getMagneticAutoAimConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getMarathonConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getMiscGUISettings (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getOptionalDevicesUsageConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getPetSystemConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getPiggyBankConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getPreferredMapsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getPremQuestsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getPremiumCreditsBonus (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getPremiumXPBonus (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getProgressiveRewardConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getRandomBattleLevelsForDemonstrator (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getRandomMapsForDemonstrator (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getReactiveCommunicationConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getSeniorityAwardsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getSettings (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getSquadRestrictions (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.getTradeInConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isAnonymizerEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isAutoSellCheckBoxEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isBattleBoostersEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isBattleNotifierEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isBlueprintDataChangedInDiff (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isChatEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isCollectorVehicleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isCommandBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isCrewBooksPurchaseEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isCrewBooksSaleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isCustomizationEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isDogTagComponentUnlockingEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isDogTagCustomizationScreenEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isDogTagEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isDogTagInBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isDogTagInPostBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isDogTagsBattleMarkerEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isElenEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isEpicBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isEpicRandomAchievementsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isEpicRandomEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isEpicRandomMarkOfMasteryEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isEpicRandomMarksOnGunEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isFieldPostEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isGlobalMapEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isHangarGeneralChatEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isHofEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isJunkCrewConversionEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isLeaguesEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isLegacyModeSelectorEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isLinkWithHoFEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isLootBoxEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isLootBoxesEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isManualEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isMapsTrainingEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isMentoringLicenseEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isNationChangeEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isOffersEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isPMBattleProgressEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isPersonalMissionsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isPhysicsSoundEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isPlayerSubscriptionsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isPreferredMapsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isPremiumInPostBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isPromoLoggingEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isReferralProgramEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isSandboxEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isSessionStatsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isShopDataChangedInDiff (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isSkillComponentsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isStorageEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isStrongholdsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isTankmanRestoreEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isTelecomRentalsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isTournamentEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isTrainingBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isTrophyDevicesEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isVehicleComparingEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isVehicleRestoreEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.isWTREnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.recertificationFormState (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.rewardBookId (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.set (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.update (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_METHOD → gui.lobby_context.ServerSettings.xppToConvert (Runtime class dictionary)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.abFeatureTestConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.advancedAchievementsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.battleMattersConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.battleRoyale (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.blueprintsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.bwHallOfFame (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.challengesConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.clanProfile (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.collectionsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.eSportCurrentSeason (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.epicBattles (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.epicMetaGame (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.eula (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.eventBattlesConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.exchangeRates (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.fileServer (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.frontline (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.giftSystemConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.ingameTournamentConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.limitedUIConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.liveOpsWebEventsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.lootBoxesTooltipConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.mapbox (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.pbhConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.peripheryRoutingConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.personalReservesConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.playLimitsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.preModerationConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.prestigeConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.prestigeMilestonesConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.productCatalog (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.rankedBattles (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.referralProgramConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.regionals (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.roaming (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.shop (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.spgRedesignFeatures (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.squadPremiumBonus (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.steamShadeConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.stronghold (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.telecomConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.tournament (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.uiLogging (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.unitAssemblerConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.vehiclePostProgression (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.w2gtConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.wgcg (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.wgnp (Runtime property descriptor)
- gui.lobby_context.ServerSettings — DECLARES_PROPERTY → gui.lobby_context.ServerSettings.winbackConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_context — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.lobby_context — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.lobby_context — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:19Z | runtime_introspection | Read-only REPL inventory: 322 symbols and 313 relationships.
