# skeletons.connection_mgr runtime API

- Module: skeletons.connection_mgr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:21Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### skeletons.connection_mgr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DisconnectReason", 
    "Event", 
    "IConnectionManager", 
    "absolute_import"
  ]
}

### skeletons.connection_mgr.DisconnectReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.connection_mgr.Event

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

### skeletons.connection_mgr.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.Event", 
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

### skeletons.connection_mgr.IConnectionManager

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

### skeletons.connection_mgr.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

### skeletons.connection_mgr.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.connection_mgr.IConnectionManager", 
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

### skeletons.connection_mgr.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.connection_mgr.DisconnectReason — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.connection_mgr.Event — DECLARES_METHOD → skeletons.connection_mgr.Event.clear (Runtime class dictionary)
- skeletons.connection_mgr.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.disconnect (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.initiateConnection (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.isConnected (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.isDisconnected (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.isStandalone (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.setLastLogin (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_METHOD → skeletons.connection_mgr.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.areaID (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.availableHosts (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.connectionMethod (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.databaseID (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.lastLoginName (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.loginName (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.peripheryID (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.serverUserName (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — DECLARES_PROPERTY → skeletons.connection_mgr.IConnectionManager.url (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:21Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
