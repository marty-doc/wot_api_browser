# gui.offers.offers_banner_controller runtime API

- Module: gui.offers.offers_banner_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:03Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### gui.offers.offers_banner_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CachePrefetchResult", 
    "Event", 
    "GuiGlobalSpaceID", 
    "IAppLoader", 
    "IConnectionManager", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IOffersBannerController", 
    "IOffersDataProvider", 
    "LUI_RULES", 
    "OfferBannerWindow", 
    "OffersBannerController", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "partial", 
    "weakref"
  ]
}

### gui.offers.offers_banner_controller.CachePrefetchResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.offers.offers_banner_controller.GuiGlobalSpaceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.offers.offers_banner_controller.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.offers.offers_banner_controller.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IConnectionManager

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

### gui.offers.offers_banner_controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager", 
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

### gui.offers.offers_banner_controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

### gui.offers.offers_banner_controller.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.offers.offers_banner_controller.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

### gui.offers.offers_banner_controller.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

### gui.offers.offers_banner_controller.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

### gui.offers.offers_banner_controller.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

### gui.offers.offers_banner_controller.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

### gui.offers.offers_banner_controller.ILobbyContext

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

### gui.offers.offers_banner_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

### gui.offers.offers_banner_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

### gui.offers.offers_banner_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext", 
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

### gui.offers.offers_banner_controller.IOffersBannerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "fini", 
    "hideBanners", 
    "init", 
    "isEnabled", 
    "onHideBanners", 
    "onShowBanners", 
    "showBanners"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.offers.offers_banner_controller.IOffersBannerController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersBannerController.hideBanners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersBannerController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersBannerController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersBannerController.showBanners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.offers.offers_banner_controller.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

### gui.offers.offers_banner_controller.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OfferBannerWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_appLoader", 
    "_finalize", 
    "_initialize", 
    "_loaded", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onOffersUpdated", 
    "_uiLoader", 
    "_updateVisibility", 
    "destroyBannerWindow", 
    "isLoaded", 
    "serverSettings", 
    "tryLoad"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.offers.offers_banner_controller.OfferBannerWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_banner_window.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OfferBannerWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_banner_window.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OfferBannerWindow._onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_banner_window.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OfferBannerWindow._updateVisibility

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_banner_window.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_banner_controller.OfferBannerWindow.destroyBannerWindow

- Kind: method
- Signature: (cls, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "offerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_banner_window.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OfferBannerWindow.isLoaded

- Kind: method
- Signature: (cls, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "offerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_banner_window.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OfferBannerWindow.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

### gui.offers.offers_banner_controller.OfferBannerWindow.tryLoad

- Kind: method
- Signature: (cls, offerID, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "offerID", 
      "controller"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_banner_window.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OffersBannerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_OffersBannerController__hasNotSeenOffers", 
    "_OffersBannerController__iNotSeenOffers", 
    "_OffersBannerController__isHangarViewLoaded", 
    "_OffersBannerController__limitedUIController", 
    "_OffersBannerController__subscribeLui", 
    "_OffersBannerController__unsubscribeLui", 
    "_appLoader", 
    "_connMgr", 
    "_loadBanners", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onConnected", 
    "_onServerSettingsChanged", 
    "_serverSettings", 
    "fini", 
    "hideBanners", 
    "init", 
    "isEnabled", 
    "showBanners"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersBannerController"
  ]
}

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__hasNotSeenOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__iNotSeenOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__isHangarViewLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__subscribeLui

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__unsubscribeLui

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OffersBannerController._loadBanners

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_banner_controller.OffersBannerController._onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_banner_controller.OffersBannerController._onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_banner_controller.OffersBannerController._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

### gui.offers.offers_banner_controller.OffersBannerController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OffersBannerController.hideBanners

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_banner_controller.OffersBannerController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OffersBannerController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_banner_controller.OffersBannerController.showBanners

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_banner_controller.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_banner_controller._logger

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

### gui.offers.offers_banner_controller.adisp_process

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

### gui.offers.offers_banner_controller.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.offers.offers_banner_controller.CachePrefetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.attachCursor (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.changeSpace (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.createBattle (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.createLobby (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.detachCursor (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.fini (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.getApp (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.handleKey (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.init (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.showLobby (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — DECLARES_METHOD → gui.offers.offers_banner_controller.IAppLoader.syncCursor (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_METHOD → gui.offers.offers_banner_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IConnectionManager.url (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_METHOD → gui.offers.offers_banner_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_METHOD → gui.offers.offers_banner_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_METHOD → gui.offers.offers_banner_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_METHOD → gui.offers.offers_banner_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_METHOD → gui.offers.offers_banner_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_METHOD → gui.offers.offers_banner_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_METHOD → gui.offers.offers_banner_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_METHOD → gui.offers.offers_banner_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_PROPERTY → gui.offers.offers_banner_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_PROPERTY → gui.offers.offers_banner_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_PROPERTY → gui.offers.offers_banner_controller.ILimitedUIController.isInited (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_PROPERTY → gui.offers.offers_banner_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController — DECLARES_PROPERTY → gui.offers.offers_banner_controller.ILimitedUIController.version (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.update (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_METHOD → gui.offers.offers_banner_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_PROPERTY → gui.offers.offers_banner_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILobbyContext — DECLARES_PROPERTY → gui.offers.offers_banner_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.IOffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersBannerController.fini (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersBannerController.hideBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersBannerController.init (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersBannerController.isEnabled (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersBannerController.showBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.fini (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.init (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.start (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.stop (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_banner_controller.IOffersDataProvider.update (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider — DECLARES_PROPERTY → gui.offers.offers_banner_controller.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.offers_banner_controller.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.OfferBannerWindow — DECLARES_METHOD → gui.offers.offers_banner_controller.OfferBannerWindow._finalize (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow — DECLARES_METHOD → gui.offers.offers_banner_controller.OfferBannerWindow._initialize (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow — DECLARES_METHOD → gui.offers.offers_banner_controller.OfferBannerWindow._onOffersUpdated (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow — DECLARES_METHOD → gui.offers.offers_banner_controller.OfferBannerWindow._updateVisibility (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow — DECLARES_METHOD → gui.offers.offers_banner_controller.OfferBannerWindow.destroyBannerWindow (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow — DECLARES_METHOD → gui.offers.offers_banner_controller.OfferBannerWindow.isLoaded (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow — DECLARES_METHOD → gui.offers.offers_banner_controller.OfferBannerWindow.tryLoad (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow — DECLARES_PROPERTY → gui.offers.offers_banner_controller.OfferBannerWindow.serverSettings (Runtime property descriptor)
- gui.offers.offers_banner_controller.OfferBannerWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__hasNotSeenOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__iNotSeenOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__subscribeLui (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__unsubscribeLui (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController._loadBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController._onConnected (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController.fini (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController.hideBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController.init (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController.isEnabled (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_METHOD → gui.offers.offers_banner_controller.OffersBannerController.showBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_PROPERTY → gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__isHangarViewLoaded (Runtime property descriptor)
- gui.offers.offers_banner_controller.OffersBannerController — DECLARES_PROPERTY → gui.offers.offers_banner_controller.OffersBannerController._serverSettings (Runtime property descriptor)
- gui.offers.offers_banner_controller.OffersBannerController — INHERITS → skeletons.gui.offers.IOffersBannerController (Runtime class __bases__)
- gui.offers.offers_banner_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.offers.offers_banner_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.offers.offers_banner_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.offers.offers_banner_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.offers.offers_banner_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.offers.offers_banner_controller — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:03Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 151 relationships.
