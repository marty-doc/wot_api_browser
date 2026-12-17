# gui.Scaleform.SystemMessagesInterface runtime API

- Module: gui.Scaleform.SystemMessagesInterface
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:38Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### gui.Scaleform.SystemMessagesInterface

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IAOGASController", 
    "IConnectionManager", 
    "IEventsNotificationsController", 
    "IGameSessionController", 
    "IItemsCache", 
    "ISystemMessages", 
    "KOREA_TIME_TILL_MIDNIGHT", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "PROTO_TYPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SESSION_CONTROL_TYPE", 
    "SM_TYPE", 
    "SessionControlAuxData", 
    "SystemMessagesInterface", 
    "absolute_import", 
    "account_helpers", 
    "dependency", 
    "g_critMemHandler", 
    "g_playerEvents", 
    "getClientLanguage", 
    "i18n", 
    "proto_getter", 
    "time"
  ]
}

### gui.Scaleform.SystemMessagesInterface.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.SystemMessagesInterface.IAOGASController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onNotifyAccount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager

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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager", 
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

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

### gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getEventsNotifications", 
    "onEventNotificationsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController.getEventsNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

### gui.Scaleform.SystemMessagesInterface.IItemsCache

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

### gui.Scaleform.SystemMessagesInterface.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

### gui.Scaleform.SystemMessagesInterface.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache", 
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

### gui.Scaleform.SystemMessagesInterface.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache", 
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

### gui.Scaleform.SystemMessagesInterface.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

### gui.Scaleform.SystemMessagesInterface.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache", 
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

### gui.Scaleform.SystemMessagesInterface.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache", 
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

### gui.Scaleform.SystemMessagesInterface.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

### gui.Scaleform.SystemMessagesInterface.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages"
}

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.KOREA_TIME_TILL_MIDNIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.SystemMessagesInterface.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.SystemMessagesInterface.LOG_ERROR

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

### gui.Scaleform.SystemMessagesInterface.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.Scaleform.SystemMessagesInterface.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.SystemMessagesInterface.SESSION_CONTROL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AOGAS", 
    "KOREA_PARENTAL_CONTROL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SessionControlAuxData(type, timeoutMS)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "timeoutMS", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SessionControlAuxData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SessionControlAuxData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData.timeoutMS

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData"
}

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData"
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_SystemMessagesInterface__AOGAS_onNotifyAccount", 
    "_SystemMessagesInterface__CMD_BLOCK_PREFIX", 
    "_SystemMessagesInterface__PROMO_BLOCK_PREFIX", 
    "_SystemMessagesInterface__checkPremiumAccountExpiry", 
    "_SystemMessagesInterface__clearLobbyListeners", 
    "_SystemMessagesInterface__gameSession_onClientNotify", 
    "_SystemMessagesInterface__onAccountShowGUI", 
    "_SystemMessagesInterface__onAvatarBecomePlayer", 
    "_SystemMessagesInterface__onConnected", 
    "_SystemMessagesInterface__onMemoryCritical", 
    "_SystemMessagesInterface__onReceiveEventNotification", 
    "_SystemMessagesInterface__processNotifications", 
    "aogas", 
    "connectionMgr", 
    "destroy", 
    "eventsNotification", 
    "gameSession", 
    "init", 
    "itemsCache", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "skeletons.gui.system_messages.ISystemMessages"
  ]
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__AOGAS_onNotifyAccount

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__checkPremiumAccountExpiry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__clearLobbyListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__gameSession_onClientNotify

- Kind: method
- Signature: (self, sessionDuration, timeTillMidnight, playTimeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sessionDuration", 
      "timeTillMidnight", 
      "playTimeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onMemoryCritical

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onReceiveEventNotification

- Kind: method
- Signature: (self, added, removed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "added", 
      "removed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__processNotifications

- Kind: method
- Signature: (self, notifications, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifications", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/SystemMessagesInterface.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.g_critMemHandler

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_MemoryCriticalController__loweredSettings", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__selfCheckInProgress", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onMemCrit", 
      "type": "Event.Event"
    }, 
    {
      "name": "_MemoryCriticalController__messages", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__needReboot", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_memoryLogger", 
      "type": "uilogging.performance.critical.loggers.MemoryCriticalLogger"
    }
  ], 
  "class": "MemoryCriticalController.MemoryCriticalController"
}

### gui.Scaleform.SystemMessagesInterface.g_playerEvents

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

### gui.Scaleform.SystemMessagesInterface.getClientLanguage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.SystemMessagesInterface.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.SystemMessagesInterface.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.SystemMessagesInterface.IAOGASController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.isAdult (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IItemsCache — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IItemsCache — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IItemsCache — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IItemsCache — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.ISystemMessages.destroy (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.ISystemMessages.init (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.ISystemMessages.proto (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.SESSION_CONTROL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._asdict (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._make (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._replace (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.SessionControlAuxData.timeoutMS (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData — DECLARES_PROPERTY → gui.Scaleform.SystemMessagesInterface.SessionControlAuxData.type (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__AOGAS_onNotifyAccount (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__checkPremiumAccountExpiry (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__clearLobbyListeners (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__gameSession_onClientNotify (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onAvatarBecomePlayer (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onConnected (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onMemoryCritical (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onReceiveEventNotification (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__processNotifications (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.destroy (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.init (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.pushI18nMessage (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.pushMessage (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface — INHERITS → skeletons.gui.system_messages.ISystemMessages (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.proto_getter — DECLARES_METHOD → gui.Scaleform.SystemMessagesInterface.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface — EXPOSES_RUNTIME_INSTANCE → MemoryCriticalController.MemoryCriticalController (Instance found in module global namespace)
- gui.Scaleform.SystemMessagesInterface — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.SystemMessagesInterface — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.SystemMessagesInterface — IMPORTS → account_helpers (Runtime module namespace reference)
- gui.Scaleform.SystemMessagesInterface — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.SystemMessagesInterface — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.SystemMessagesInterface — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:38Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 92 relationships.
