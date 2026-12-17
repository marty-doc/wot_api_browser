# account_helpers.settings_core.InterfaceScaleManager runtime API

- Module: account_helpers.settings_core.InterfaceScaleManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:20Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### account_helpers.settings_core.InterfaceScaleManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "IConnectionManager", 
    "InterfaceScaleManager", 
    "absolute_import", 
    "dependency", 
    "g_guiResetters", 
    "graphics", 
    "settings_constants", 
    "weakref"
  ]
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager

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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager", 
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

### account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.IConnectionManager"
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "changeScale", 
    "connectionMgr", 
    "fini", 
    "get", 
    "getIndex", 
    "getScaleByIndex", 
    "getScaleOptions", 
    "init", 
    "onScaleChanged", 
    "onScaleExactlyChanged", 
    "onSettingsChanged", 
    "scaleChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.changeScale

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.getScaleByIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ind", 
      "powerOfTwo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.getScaleOptions

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.scaleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/InterfaceScaleManager.py", 
    "first_line": 59, 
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

- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.disconnect (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.initiateConnection (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.isConnected (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.isDisconnected (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.isStandalone (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.setLastLogin (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.areaID (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.availableHosts (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.connectionMethod (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.databaseID (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.lastLoginName (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.loginName (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.peripheryID (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.serverUserName (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — DECLARES_PROPERTY → account_helpers.settings_core.InterfaceScaleManager.IConnectionManager.url (Runtime property descriptor)
- account_helpers.settings_core.InterfaceScaleManager.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.changeScale (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.fini (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.get (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.getIndex (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.getScaleByIndex (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.getScaleOptions (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.init (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.onSettingsChanged (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — DECLARES_METHOD → account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager.scaleChanged (Runtime class dictionary)
- account_helpers.settings_core.InterfaceScaleManager.InterfaceScaleManager — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.InterfaceScaleManager — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers.settings_core.InterfaceScaleManager — IMPORTS → Event (Runtime module namespace reference)
- account_helpers.settings_core.InterfaceScaleManager — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- account_helpers.settings_core.InterfaceScaleManager — IMPORTS → gui.shared.utils.graphics (Runtime module namespace reference)
- account_helpers.settings_core.InterfaceScaleManager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.settings_core.InterfaceScaleManager — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:20Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 39 relationships.
