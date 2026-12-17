# gui.Scaleform.daapi.view.login.LoginQueue runtime API

- Module: gui.Scaleform.daapi.view.login.LoginQueue
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:21Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.login.LoginQueue

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ArgsEvent", 
    "EVENT_BUS_SCOPE", 
    "IConnectionManager", 
    "LoginEvent", 
    "LoginEventEx", 
    "LoginQueue", 
    "LoginQueueWindowMeta", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.ArgsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "UPDATE_ARGS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager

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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager", 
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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CANCEL_LGN_QUEUE", 
    "CONNECTION_FAILED", 
    "DISCONNECTION_STARTED", 
    "LOGIN_VIEW_READY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginEventEx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ON_LOGIN_QUEUE_CLOSED", 
    "SWITCH_LOGIN_QUEUE_TO_AUTO"
  ], 
  "bases": [
    "gui.shared.events.LoginEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LoginQueue__onCancelLoginQueue", 
    "_LoginQueue__onUpdateArgs", 
    "_LoginQueue__updateData", 
    "_LoginQueue__updateTexts", 
    "_LoginQueue__windowClosing", 
    "_dispose", 
    "_populate", 
    "connectionMgr", 
    "onAutoLoginClick", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__onCancelLoginQueue

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__onUpdateArgs

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__updateData

- Kind: method
- Signature: (self, title, message, cancelLabel, showAutoLoginBtn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "title", 
      "message", 
      "cancelLabel", 
      "showAutoLoginBtn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__updateTexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__windowClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onAutoLoginClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setCancelLabelS", 
    "as_setMessageS", 
    "as_setTitleS", 
    "as_showAutoLoginBtnS", 
    "onAutoLoginClick", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setCancelLabelS

- Kind: method
- Signature: (self, cancelLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cancelLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LoginQueueWindowMeta.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setMessageS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LoginQueueWindowMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LoginQueueWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_showAutoLoginBtnS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LoginQueueWindowMeta.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.onAutoLoginClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LoginQueueWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LoginQueueWindowMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.login.LoginQueue.ArgsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginEventEx — INHERITS → gui.shared.events.LoginEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setCancelLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_showAutoLoginBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.onAutoLoginClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__onCancelLoginQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__onUpdateArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__updateTexts (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__windowClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onAutoLoginClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue — INHERITS → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:21Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 46 relationships.
