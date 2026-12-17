# gui.login.social_networks.WebBridge runtime API

- Module: gui.login.social_networks.WebBridge
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:38Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### gui.login.social_networks.WebBridge

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "EncryptingThreadedDataServer", 
    "Event", 
    "GUI_SETTINGS", 
    "HAS_DEV_RESOURCES", 
    "IConnectionManager", 
    "ThreadedDataServer", 
    "Waiting", 
    "WebBridge", 
    "_STATUS", 
    "base64compat", 
    "dependency", 
    "getLanguageCode", 
    "quote_plus", 
    "socket", 
    "urlencode"
  ]
}

### gui.login.social_networks.WebBridge.EncryptingThreadedDataServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "gui.login.social_networks.DataServer.EncryptingDataServer"
  ]
}

### gui.login.social_networks.WebBridge.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.login.social_networks.WebBridge.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.GUI_SETTINGS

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

### gui.login.social_networks.WebBridge.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.login.social_networks.WebBridge.IConnectionManager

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

### gui.login.social_networks.WebBridge.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager", 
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

### gui.login.social_networks.WebBridge.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

### gui.login.social_networks.WebBridge.ThreadedDataServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "gui.login.social_networks.DataServer.DataServer"
  ]
}

### gui.login.social_networks.WebBridge.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.social_networks.WebBridge.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.WebBridge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_WebBridge__finiDataServer", 
    "_WebBridge__getWgniBaseURL", 
    "_WebBridge__getWgniParams", 
    "_WebBridge__initDataServer", 
    "_WebBridge__onDataServerReceivedData", 
    "connectionMgr", 
    "fini", 
    "initiateLogin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__finiDataServer

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__getWgniBaseURL

- Kind: method
- Signature: (isRegistration=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__getWgniParams

- Kind: method
- Signature: (self, isExternal, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isExternal", 
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__initDataServer

- Kind: method
- Signature: (self, enableEncryption)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enableEncryption"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__onDataServerReceivedData

- Kind: method
- Signature: (self, token, spaID, socialNetwork)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "token", 
      "spaID", 
      "socialNetwork"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.WebBridge.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.WebBridge.initiateLogin

- Kind: method
- Signature: (self, loginParams, isExternal, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "loginParams", 
      "isExternal", 
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge._STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HTTP_SERVER_ERROR", 
    "OK", 
    "WEB_BROWSER_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.social_networks.WebBridge.getLanguageCode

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
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.quote_plus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "safe"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.WebBridge.urlencode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "query", 
      "doseq"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1315, 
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

- gui.login.social_networks.WebBridge.EncryptingThreadedDataServer — INHERITS → SocketServer.ThreadingMixIn (Runtime class __bases__)
- gui.login.social_networks.WebBridge.EncryptingThreadedDataServer — INHERITS → gui.login.social_networks.DataServer.EncryptingDataServer (Runtime class __bases__)
- gui.login.social_networks.WebBridge.Event — DECLARES_METHOD → gui.login.social_networks.WebBridge.Event.clear (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.disconnect (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.isConnected (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_METHOD → gui.login.social_networks.WebBridge.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.areaID (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.databaseID (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.loginName (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — DECLARES_PROPERTY → gui.login.social_networks.WebBridge.IConnectionManager.url (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.WebBridge.ThreadedDataServer — INHERITS → SocketServer.ThreadingMixIn (Runtime class __bases__)
- gui.login.social_networks.WebBridge.ThreadedDataServer — INHERITS → gui.login.social_networks.DataServer.DataServer (Runtime class __bases__)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.cancelCallback (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.close (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.getWaiting (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.getWaitingView (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.hide (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.isOpened (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.isResumeLocked (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.isSuspended (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.isVisible (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.resume (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.rollback (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.show (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.snapshort (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — DECLARES_METHOD → gui.login.social_networks.WebBridge.Waiting.suspend (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.WebBridge.WebBridge — DECLARES_METHOD → gui.login.social_networks.WebBridge.WebBridge._WebBridge__finiDataServer (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge — DECLARES_METHOD → gui.login.social_networks.WebBridge.WebBridge._WebBridge__getWgniBaseURL (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge — DECLARES_METHOD → gui.login.social_networks.WebBridge.WebBridge._WebBridge__getWgniParams (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge — DECLARES_METHOD → gui.login.social_networks.WebBridge.WebBridge._WebBridge__initDataServer (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge — DECLARES_METHOD → gui.login.social_networks.WebBridge.WebBridge._WebBridge__onDataServerReceivedData (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge — DECLARES_METHOD → gui.login.social_networks.WebBridge.WebBridge.fini (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge — DECLARES_METHOD → gui.login.social_networks.WebBridge.WebBridge.initiateLogin (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.WebBridge._STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.WebBridge — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.social_networks.WebBridge — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.login.social_networks.WebBridge — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.login.social_networks.WebBridge — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- gui.login.social_networks.WebBridge — IMPORTS → socket (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:38Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 60 relationships.
