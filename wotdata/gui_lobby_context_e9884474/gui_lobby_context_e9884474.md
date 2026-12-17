# gui.lobby_context runtime API

- Module: gui.lobby_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:27Z
- Symbols: 322
- Resources: 0

## Runtime symbols

### gui.lobby_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "attribute_count": 4, 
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
  "owner_class": "gui.lobby_context.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 10, 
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
  "owner_class": "gui.lobby_context.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 34, 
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
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.lobby_context.Int32IDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.lobby_context.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.lobby_context.LobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.lobby_context.LobbyContext._isSkipPeripheryChecking

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getEpicBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.isFightButtonPressPossible

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.lobby_context.LobbyContext.isHeaderNavigationPossible

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.lobby_context.LobbyContext.isPeripheryAvailable

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.lobby_context.LobbyContext.isPlatoonCreationPossible

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContextChangeListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.lobby_context.LobbyContextChangeListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_ctx_listener.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.LobbyContextChangeListener.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.LobbyContextChangeListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_ctx_listener.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 0, 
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
  "attribute_count": 196, 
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsName", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateABFeatureTestConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateBattleMatters

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateBattleRoyale

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateBlueprints

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateClanProfile

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateCollectionsConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateEULA

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateEasyTankEquipConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateEpic

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateEventBattles

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateExchangeRates

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateGiftSystemConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateIngameTournamentConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateLimitedUIConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxSystemConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateMapbox

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePeripheryRoutingConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePersonalReserves

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePlayLimitsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePreModerationConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateProgressiveReward

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateRanked

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateReactiveCommunicationConfig

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateReferralProgramConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateSeniorityAwards

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateShop

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateSquadBonus

- Kind: method
- Signature: (self, sourceSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateSteamShadeConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateTournamentsConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateUILogging

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateUnitAssemblerConfig

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateW2GTConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateWgcg

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateWgnp

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings._ServerSettings__updateWinbackConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getActiveTestConfirmationConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getAdditionalBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getBattlePassConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getBlueprintsConvertSaleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getClansConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getConfigModel

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getCrystalRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getCustomizationQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getDailyQuestConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getDisabledPMOperations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getDisabledPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getDogTagsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getEasyTankEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getHeroVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getLootBoxConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getLootBoxSystemConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getLootBoxesTooltipConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getMagneticAutoAimConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getMarathonConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getMiscGUISettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getOptionalDevicesUsageConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getPetSystemConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getPiggyBankConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getPreferredMapsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getPremQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getPremiumCreditsBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getPremiumXPBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getProgressiveRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getRandomBattleLevelsForDemonstrator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getRandomMapsForDemonstrator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getReactiveCommunicationConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getSeniorityAwardsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.getTradeInConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isAutoSellCheckBoxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isBattleBoostersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isBattleNotifierEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isBlueprintDataChangedInDiff

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isCollectorVehicleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isCommandBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isCrewBooksPurchaseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isCrewBooksSaleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isDogTagComponentUnlockingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isDogTagCustomizationScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isDogTagEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isDogTagInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isDogTagInPostBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isDogTagsBattleMarkerEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isElenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isEpicBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isEpicRandomAchievementsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isEpicRandomEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isEpicRandomMarkOfMasteryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isEpicRandomMarksOnGunEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isFieldPostEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isGlobalMapEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isHangarGeneralChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isHofEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isJunkCrewConversionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isLeaguesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isLegacyModeSelectorEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isLinkWithHoFEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isLootBoxEnabled

- Kind: method
- Signature: (self, boxId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isLootBoxesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isManualEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isMapsTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isMentoringLicenseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isNationChangeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isOffersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isPMBattleProgressEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isPersonalMissionsEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isPhysicsSoundEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isPlayerSubscriptionsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isPlayerSubscriptionsEntrypointHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isPreferredMapsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isPremiumInPostBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isPromoLoggingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isReferralProgramEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isSandboxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isSessionStatsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isShopDataChangedInDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "fieldName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isSkillComponentsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isStorageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isStrongholdsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isTankmanRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isTournamentEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isTrainingBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isTrophyDevicesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isVehicleComparingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isVehicleRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.ServerSettings.isWTREnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.lobby_context.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context._switchAudioState

- Kind: function
- Signature: (miscGuiSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "miscGuiSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_context.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_context.setSpatialAudioEnabled

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setSpatialAudioEnabled(arg0: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setSpatialAudioEnabled(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.lobby_context.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T12:25:27Z | runtime_introspection | Read-only REPL inventory: 322 symbols and 313 relationships.
