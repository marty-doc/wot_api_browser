# gui.platform.base.controller runtime API

- Module: gui.platform.base.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:16Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.platform.base.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AsyncReturn", 
    "IConnectionManager", 
    "IPlatformRequestController", 
    "PlatformRequestController", 
    "PlatformRequester", 
    "REQUEST_TIMEOUT", 
    "dependency", 
    "logger", 
    "typing", 
    "wg_async"
  ]
}

### gui.platform.base.controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.platform.base.controller.IConnectionManager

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

### gui.platform.base.controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IConnectionManager", 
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

### gui.platform.base.controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

### gui.platform.base.controller.IPlatformRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.controller.IPlatformRequestController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IPlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/controller.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.controller.IPlatformRequestController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.IPlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/controller.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.controller.PlatformRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_request", 
    "_start", 
    "_stop", 
    "connectionMgr", 
    "fini", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

### gui.platform.base.controller.PlatformRequestController._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.PlatformRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.base.controller.PlatformRequestController._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.PlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.controller.PlatformRequestController._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.PlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.controller.PlatformRequestController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.PlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.controller.PlatformRequestController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.PlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/controller.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.controller.PlatformRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.controller.PlatformRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.PlatformRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/requester.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.controller.PlatformRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.controller.PlatformRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.base.controller.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_METHOD → gui.platform.base.controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.base.controller.IConnectionManager.url (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.controller.IPlatformRequestController — DECLARES_METHOD → gui.platform.base.controller.IPlatformRequestController.fini (Runtime class dictionary)
- gui.platform.base.controller.IPlatformRequestController — DECLARES_METHOD → gui.platform.base.controller.IPlatformRequestController.init (Runtime class dictionary)
- gui.platform.base.controller.IPlatformRequestController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.controller.PlatformRequestController — DECLARES_METHOD → gui.platform.base.controller.PlatformRequestController._request (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController — DECLARES_METHOD → gui.platform.base.controller.PlatformRequestController._start (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController — DECLARES_METHOD → gui.platform.base.controller.PlatformRequestController._stop (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController — DECLARES_METHOD → gui.platform.base.controller.PlatformRequestController.fini (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController — DECLARES_METHOD → gui.platform.base.controller.PlatformRequestController.init (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.base.controller.PlatformRequester — DECLARES_METHOD → gui.platform.base.controller.PlatformRequester.clear (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequester — DECLARES_METHOD → gui.platform.base.controller.PlatformRequester.request (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.controller — IMPORTS → gui.platform.base.logger (Runtime module namespace reference)
- gui.platform.base.controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.base.controller — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.base.controller — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:16Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 40 relationships.
