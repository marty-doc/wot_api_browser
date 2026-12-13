# web.web_client_api.request.access_token runtime API

- Module: web.web_client_api.request.access_token
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:16Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### web.web_client_api.request.access_token

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AccessTokenWebApiMixin", 
    "Field", 
    "IConnectionManager", 
    "IWebController", 
    "W2CSchema", 
    "_RequestAccessTokenSchema", 
    "absolute_import", 
    "dependency", 
    "time_utils", 
    "w2c"
  ]
}

### web.web_client_api.request.access_token.AccessTokenWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_connectionMgr", 
    "_webCtrl", 
    "accessToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.access_token.AccessTokenWebApiMixin.accessToken

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.AccessTokenWebApiMixin"
}

### web.web_client_api.request.access_token.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.access_token.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.Field"
}

### web.web_client_api.request.access_token.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.Field"
}

### web.web_client_api.request.access_token.IConnectionManager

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

### web.web_client_api.request.access_token.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IConnectionManager"
}

### web.web_client_api.request.access_token.IWebController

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

### web.web_client_api.request.access_token.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.access_token.IWebController"
}

### web.web_client_api.request.access_token.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.request.access_token._RequestAccessTokenSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "force"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.request.access_token.w2c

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

- web.web_client_api.request.access_token.AccessTokenWebApiMixin — DECLARES_METHOD → web.web_client_api.request.access_token.AccessTokenWebApiMixin.accessToken (Runtime class dictionary)
- web.web_client_api.request.access_token.AccessTokenWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.access_token.Field — DECLARES_METHOD → web.web_client_api.request.access_token.Field.hasType (Runtime class dictionary)
- web.web_client_api.request.access_token.Field — DECLARES_METHOD → web.web_client_api.request.access_token.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.request.access_token.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.disconnect (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.initiateConnection (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.isConnected (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.isDisconnected (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.isStandalone (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.setLastLogin (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.access_token.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.areaID (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.availableHosts (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.connectionMethod (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.databaseID (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.lastLoginName (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.loginName (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.peripheryID (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.serverUserName (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.access_token.IConnectionManager.url (Runtime property descriptor)
- web.web_client_api.request.access_token.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.addListener (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.changeState (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.fini (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.getAccessTokenData (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.getAccountProfile (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.getClanCommonData (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.getClanDbID (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.getClanDossier (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.getLimits (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.getStateID (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.getWebRequester (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.init (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.invalidate (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.isAvailable (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.isEnabled (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.isLoggedOn (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.login (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.onStateUpdated (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.removeListener (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.requestUsers (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.resyncLogin (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.sendRequest (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.start (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.stop (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_METHOD → web.web_client_api.request.access_token.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- web.web_client_api.request.access_token.IWebController — DECLARES_PROPERTY → web.web_client_api.request.access_token.IWebController.isStarted (Runtime property descriptor)
- web.web_client_api.request.access_token.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.access_token.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.request.access_token._RequestAccessTokenSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.request.access_token — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.request.access_token — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:16Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 60 relationships.
