# gui.Scaleform.daapi.view.lobby.prime_time_view_base runtime API

- Module: gui.Scaleform.daapi.view.lobby.prime_time_view_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:53Z
- Symbols: 125
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.prime_time_view_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "IPreQueueListener", 
    "IReloginController", 
    "LobbySubView", 
    "Notifiable", 
    "PeriodicNotifier", 
    "PrbAction", 
    "PrimeTimeMeta", 
    "PrimeTimeStatus", 
    "PrimeTimeViewBase", 
    "PrimeTimesServersDataProvider", 
    "R", 
    "REQUEST_RATE", 
    "ServerListItemPresenter", 
    "StubPresenterClass", 
    "_PING_MAX_VALUE", 
    "_emptyFmt", 
    "absolute_import", 
    "actions", 
    "adisp_process", 
    "backport", 
    "constants", 
    "dependency", 
    "event_dispatcher", 
    "g_preDefinedHosts", 
    "makePingStatusIcon", 
    "makeServerString", 
    "text_styles", 
    "time", 
    "time_utils", 
    "total_ordering", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.HOST_AVAILABILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager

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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPreQueueSettingsChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onArenaJoinFailure

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onEnqueueError

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onKickedFromArena

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onPreQueueSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "onStoppedHandler", 
      "extraChainSteps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "as_getServersDPS", 
    "as_setDataS", 
    "closeView", 
    "selectServer"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrimeTimeMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.as_getServersDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrimeTimeMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrimeTimeMeta.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrimeTimeMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.selectServer

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrimeTimeMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_PrimeTimeViewBase__buildDataProvider", 
    "_PrimeTimeViewBase__buildServersList", 
    "_PrimeTimeViewBase__close", 
    "_PrimeTimeViewBase__continue", 
    "_PrimeTimeViewBase__getExtraSteps", 
    "_PrimeTimeViewBase__getInfoUpdatePeriod", 
    "_PrimeTimeViewBase__invalidateServersPing", 
    "_PrimeTimeViewBase__onNotifierTriggered", 
    "_PrimeTimeViewBase__onServersUpdate", 
    "_PrimeTimeViewBase__tryGoToHangar", 
    "_PrimeTimeViewBase__updateSelectedServer", 
    "_PrimeTimeViewBase__updateSelectedServerData", 
    "_PrimeTimeViewBase__updateServersDP", 
    "_PrimeTimeViewBase__updateServersList", 
    "_RES_ROOT", 
    "_clearView", 
    "_connectionMgr", 
    "_dispose", 
    "_getActualServers", 
    "_getController", 
    "_getPrbActionName", 
    "_getPrbForcedActionName", 
    "_getServerText", 
    "_getStatusText", 
    "_getTimeText", 
    "_getWarningIcon", 
    "_hasAvailableServers", 
    "_initView", 
    "_isAlertBGVisible", 
    "_onControllerUpdated", 
    "_populate", 
    "_prepareData", 
    "_reloginController", 
    "_serverPresenterClass", 
    "_startControllerListening", 
    "_stopControllerListening", 
    "apply", 
    "closeView", 
    "selectServer"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__buildDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__buildServersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__continue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__getExtraSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__getInfoUpdatePeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__invalidateServersPing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__onNotifierTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__onServersUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__tryGoToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateServersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateServersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._clearView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getActualServers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getPrbActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getPrbForcedActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getServerText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "serverList", 
      "serverInfo", 
      "isServerNameShort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getStatusText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getTimeText

- Kind: method
- Signature: (self, serverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getWarningIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._hasAvailableServers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._initView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._isAlertBGVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._onControllerUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._prepareData

- Kind: method
- Signature: (self, serverList, serverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "serverList", 
      "serverInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._startControllerListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._stopControllerListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.selectServer

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PrimeTimesServersDataProvider__getMaxPrimeTimes", 
    "_makeVO", 
    "getDefaultSelectedServer", 
    "updatePrimeTimes"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider._PrimeTimesServersDataProvider__getMaxPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider._makeVO

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider.getDefaultSelectedServer

- Kind: method
- Signature: (self, serversList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serversList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider.updatePrimeTimes

- Kind: method
- Signature: (self, primeTimesForDay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primeTimesForDay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.REQUEST_RATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_RES_ROOT", 
    "_ServerListItemPresenter__getPrimeTimeStatus", 
    "_ServerListItemPresenter__invalidatePrimeTimeStatus", 
    "_buildTooltip", 
    "_compare", 
    "_getIsAvailable", 
    "asDict", 
    "deltaFormatter", 
    "getName", 
    "getPeripheryID", 
    "getPingStatus", 
    "getPingValue", 
    "getShortName", 
    "getTimeLeft", 
    "invalidatePingData", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "statusDeltaFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._buildTooltip

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._getIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.deltaFormatter

- Kind: method
- Signature: (cls, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPeripheryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPingStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPingValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.invalidatePingData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.statusDeltaFormatter

- Kind: method
- Signature: (cls, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildTooltip"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass._buildTooltip

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base._PING_MAX_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base._emptyFmt

- Kind: function
- Signature: (*_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.adisp_process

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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.g_preDefinedHosts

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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.makePingStatusIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pingStatus", 
      "colorBlindName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/servers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.makeServerString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "serverInfo", 
      "isServerNameShort", 
      "customTextId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.total_ordering

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 53, 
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

- gui.Scaleform.daapi.view.lobby.prime_time_view_base.HOST_AVAILABILITY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onArenaJoinFailure (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onDequeued (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onEnqueueError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onKickedFromArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onKickedFromQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onPreQueueSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController.doRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.addNotificator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.addNotificators (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.clearNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.startNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.stopNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.as_getServersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.selectServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta — INHERITS → gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__buildDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__buildServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__continue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__getExtraSteps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__getInfoUpdatePeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__invalidateServersPing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__onNotifierTriggered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__onServersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__tryGoToHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateServersDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._clearView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getActualServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getPrbActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getPrbForcedActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getServerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getStatusText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getTimeText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getWarningIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._hasAvailableServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._initView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._isAlertBGVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._onControllerUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._prepareData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._startControllerListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._stopControllerListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.selectServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — INHERITS → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider._PrimeTimesServersDataProvider__getMaxPrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider.getDefaultSelectedServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider.updatePrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider — INHERITS → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.REQUEST_RATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._getIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.deltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPeripheryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPingValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getShortName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.invalidatePingData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.statusDeltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass — INHERITS → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → gui.shared.actions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → time (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:53Z | runtime_introspection | Read-only REPL inventory: 125 symbols and 130 relationships.
