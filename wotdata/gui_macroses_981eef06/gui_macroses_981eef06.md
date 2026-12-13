# gui.macroses runtime API

- Module: gui.macroses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:26Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### gui.macroses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "IConnectionManager", 
    "ILoginManager", 
    "IMarathonEventsController", 
    "IWebController", 
    "absolute_import", 
    "addParamsToUrlQuery", 
    "adisp_async", 
    "adisp_process", 
    "base64compat", 
    "constants", 
    "dependency", 
    "getAreaID", 
    "getAsyncMacroses", 
    "getAuthRealm", 
    "getClanDBID", 
    "getClientLanguage", 
    "getCurrentRealm", 
    "getDatabaseID", 
    "getEncodedLogin", 
    "getLanguageCode", 
    "getMarathonPackage", 
    "getMarathonStylePackage", 
    "getPeripheryID", 
    "getQuotedLogin", 
    "getSyncMacroses", 
    "getTargetURL", 
    "getUnitServerID", 
    "getUrlParams", 
    "getWgniToken", 
    "isSteamClient", 
    "quote_plus"
  ]
}

### gui.macroses.IConnectionManager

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

### gui.macroses.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IConnectionManager"
}

### gui.macroses.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.macroses.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.ILoginManager"
}

### gui.macroses.IMarathonEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.macroses.IMarathonEventsController.addMarathon

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.delMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.doesShowAnyMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.getFirstEnabledMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.getMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.getMarathons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.getPrefix

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.getPrimaryMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.getVisibleInPostBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IMarathonEventsController.isAnyActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IMarathonEventsController"
}

### gui.macroses.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.macroses.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.macroses.IWebController"
}

### gui.macroses.addParamsToUrlQuery

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getAreaID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getAsyncMacroses

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getAuthRealm

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getClanDBID

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getClientLanguage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getCurrentRealm

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getDatabaseID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getEncodedLogin

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getLanguageCode

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getMarathonPackage

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getMarathonStylePackage

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getPeripheryID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getQuotedLogin

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getSyncMacroses

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getTargetURL

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getUnitServerID

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getUrlParams

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.getWgniToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.isSteamClient

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.macroses.quote_plus

- Kind: function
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

- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.disconnect (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.isConnected (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_METHOD → gui.macroses.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.areaID (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.databaseID (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.loginName (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.macroses.IConnectionManager — DECLARES_PROPERTY → gui.macroses.IConnectionManager.url (Runtime property descriptor)
- gui.macroses.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.fini (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.getPreference (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.init (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.stopWgc (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_METHOD → gui.macroses.ILoginManager.writePreferences (Runtime class dictionary)
- gui.macroses.ILoginManager — DECLARES_PROPERTY → gui.macroses.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.macroses.ILoginManager — DECLARES_PROPERTY → gui.macroses.ILoginManager.servers (Runtime property descriptor)
- gui.macroses.ILoginManager — DECLARES_PROPERTY → gui.macroses.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.macroses.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — DECLARES_METHOD → gui.macroses.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.macroses.IMarathonEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.addListener (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.changeState (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.fini (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.getAccountProfile (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.getClanCommonData (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.getClanDbID (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.getClanDossier (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.getLimits (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.getStateID (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.getWebRequester (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.init (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.invalidate (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.isAvailable (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.isEnabled (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.isLoggedOn (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.login (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.onStateUpdated (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.removeListener (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.requestUsers (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.resyncLogin (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.sendRequest (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.start (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.stop (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_METHOD → gui.macroses.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.macroses.IWebController — DECLARES_PROPERTY → gui.macroses.IWebController.isStarted (Runtime property descriptor)
- gui.macroses.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.macroses — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.macroses — IMPORTS → constants (Runtime module namespace reference)
- gui.macroses — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.macroses — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:26Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 90 relationships.
