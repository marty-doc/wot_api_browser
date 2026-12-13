# connection_mgr runtime API

- Module: connection_mgr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:47Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### connection_mgr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_URL", 
    "BigWorld", 
    "CONNECTION_METHOD", 
    "ConnectionData", 
    "ConnectionManager", 
    "Event", 
    "EventManager", 
    "IConnectionManager", 
    "INVALID_TOKEN2_EXPIRED", 
    "LOGIN_STATUS", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "ResMgr", 
    "SafeEvent", 
    "_MAX_RECONNECTION_TIMEOUT", 
    "_MIN_RECONNECTION_TIMEOUT", 
    "_RECONNECTION_TIMEOUT_INCREMENT", 
    "absolute_import", 
    "constants", 
    "g_playerEvents", 
    "g_preDefinedHosts", 
    "getClientLanguage", 
    "hashlib", 
    "isValidClientVersion", 
    "json", 
    "nextTick", 
    "pwd_token", 
    "uniprof"
  ]
}

### connection_mgr.AUTO_LOGIN_QUERY_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### connection_mgr.CONNECTION_METHOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASIC", 
    "TOKEN", 
    "TOKEN2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### connection_mgr.ConnectionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### connection_mgr.ConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_ConnectionManager__connect", 
    "_ConnectionManager__getRetryConnectionPeriod", 
    "_ConnectionManager__processKick", 
    "_ConnectionManager__processQueue", 
    "_ConnectionManager__reconnect", 
    "_ConnectionManager__serverResponseHandler", 
    "_ConnectionManager__setConnectionData", 
    "_ConnectionManager__setHostData", 
    "_ConnectionManager__setHostDataAndConnect", 
    "_ConnectionManager__swtichToToken2", 
    "_ConnectionManager__tryConnect", 
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "fini", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "lastSessionID", 
    "loginName", 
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
    "skeletons.connection_mgr.IConnectionManager"
  ]
}

### connection_mgr.ConnectionManager._ConnectionManager__connect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__getRetryConnectionPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__processKick

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__processQueue

- Kind: method
- Signature: (self, queueNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__reconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__serverResponseHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__setConnectionData

- Kind: method
- Signature: (self, params, password)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__setHostData

- Kind: method
- Signature: (self, predefinedHost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__setHostDataAndConnect

- Kind: method
- Signature: (self, predefinedHost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__swtichToToken2

- Kind: method
- Signature: (self, token2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager._ConnectionManager__tryConnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.lastSessionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.ConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

### connection_mgr.Event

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

### connection_mgr.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.Event"
}

### connection_mgr.EventManager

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

### connection_mgr.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.EventManager"
}

### connection_mgr.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.EventManager"
}

### connection_mgr.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.EventManager"
}

### connection_mgr.IConnectionManager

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

### connection_mgr.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

### connection_mgr.INVALID_TOKEN2_EXPIRED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### connection_mgr.LOGIN_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ALREADY_ONLINE_LOCALLY", 
    "CANCELLED", 
    "CONNECTION_FAILED", 
    "DNS_LOOKUP_FAILED", 
    "LOGGED_ON", 
    "LOGGED_ON_OFFLINE", 
    "LOGIN_BAD_PROTOCOL_VERSION", 
    "LOGIN_CUSTOM_DEFINED_ERROR", 
    "LOGIN_REJECTED_ALREADY_LOGGED_IN", 
    "LOGIN_REJECTED_BAD_DIGEST", 
    "LOGIN_REJECTED_BAN", 
    "LOGIN_REJECTED_DB_GENERAL_FAILURE", 
    "LOGIN_REJECTED_DB_NOT_READY", 
    "LOGIN_REJECTED_ILLEGAL_CHARACTERS", 
    "LOGIN_REJECTED_INVALID_PASSWORD", 
    "LOGIN_REJECTED_NO_SUCH_USER", 
    "LOGIN_REJECTED_RATE_LIMITED", 
    "LOGIN_REJECTED_SERVER_NOT_READY", 
    "NOT_SET", 
    "SESSION_END", 
    "UNKNOWN_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### connection_mgr.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### connection_mgr.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### connection_mgr.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### connection_mgr.SafeEvent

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

### connection_mgr._MAX_RECONNECTION_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### connection_mgr._MIN_RECONNECTION_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### connection_mgr._RECONNECTION_TIMEOUT_INCREMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### connection_mgr.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### connection_mgr.g_preDefinedHosts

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

### connection_mgr.getClientLanguage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### connection_mgr.isValidClientVersion

- Kind: function
- Signature: (clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### connection_mgr.nextTick

- Kind: function
- Signature: (func)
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

- connection_mgr.CONNECTION_METHOD — INHERITS → __builtin__.object (Runtime class __bases__)
- connection_mgr.ConnectionData — INHERITS → __builtin__.object (Runtime class __bases__)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__connect (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__getRetryConnectionPeriod (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__processKick (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__processQueue (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__reconnect (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__serverResponseHandler (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__setConnectionData (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__setHostData (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__setHostDataAndConnect (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__swtichToToken2 (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager._ConnectionManager__tryConnect (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.checkClientServerVersions (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.disconnect (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.fini (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.initiateConnection (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.isConnected (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.isDisconnected (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.isStandalone (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.setKickedFromServer (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.setLastLogin (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_METHOD → connection_mgr.ConnectionManager.stopRetryConnection (Runtime class dictionary)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.areaID (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.availableHosts (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.connectionMethod (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.databaseID (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.lastLoginName (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.lastSessionID (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.loginName (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.peripheryID (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.serverUserName (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.serverUserNameShort (Runtime property descriptor)
- connection_mgr.ConnectionManager — DECLARES_PROPERTY → connection_mgr.ConnectionManager.url (Runtime property descriptor)
- connection_mgr.ConnectionManager — INHERITS → skeletons.connection_mgr.IConnectionManager (Runtime class __bases__)
- connection_mgr.EventManager — DECLARES_METHOD → connection_mgr.EventManager.clear (Runtime class dictionary)
- connection_mgr.EventManager — DECLARES_METHOD → connection_mgr.EventManager.register (Runtime class dictionary)
- connection_mgr.EventManager — DECLARES_PROPERTY → connection_mgr.EventManager.hasAnyListener (Runtime property descriptor)
- connection_mgr.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- connection_mgr.Event — DECLARES_METHOD → connection_mgr.Event.clear (Runtime class dictionary)
- connection_mgr.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.disconnect (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.initiateConnection (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.isConnected (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.isDisconnected (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.isStandalone (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.setLastLogin (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_METHOD → connection_mgr.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.areaID (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.availableHosts (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.connectionMethod (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.databaseID (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.lastLoginName (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.loginName (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.peripheryID (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.serverUserName (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- connection_mgr.IConnectionManager — DECLARES_PROPERTY → connection_mgr.IConnectionManager.url (Runtime property descriptor)
- connection_mgr.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- connection_mgr.LOGIN_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- connection_mgr.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- connection_mgr — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- connection_mgr — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- connection_mgr — IMPORTS → BigWorld (Runtime module namespace reference)
- connection_mgr — IMPORTS → ResMgr (Runtime module namespace reference)
- connection_mgr — IMPORTS → constants (Runtime module namespace reference)
- connection_mgr — IMPORTS → hashlib (Runtime module namespace reference)
- connection_mgr — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- connection_mgr — IMPORTS → json (Runtime module namespace reference)
- connection_mgr — IMPORTS → pwd_token (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:55Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 78 relationships.
