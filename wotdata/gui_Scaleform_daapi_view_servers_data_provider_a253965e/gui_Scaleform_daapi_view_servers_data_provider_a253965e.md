# gui.Scaleform.daapi.view.servers_data_provider runtime API

- Module: gui.Scaleform.daapi.view.servers_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:54Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.servers_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_URL", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "ISettingsCore", 
    "PING_STATUSES", 
    "R", 
    "ServersDataProvider", 
    "SortableDAAPIDataProvider", 
    "_INDICATOR_STATUSES", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatPingStatus", 
    "g_preDefinedHosts", 
    "icons", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider.AUTO_LOGIN_QUERY_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.servers_data_provider.HOST_AVAILABILITY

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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager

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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager", 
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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.PING_STATUSES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "NORM", 
    "REQUESTED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_ServersDataProvider__PING_MAX_VALUE", 
    "_ServersDataProvider__checkPingForValidStatus", 
    "_ServersDataProvider__clearLists", 
    "_ServersDataProvider__connectionManager", 
    "_ServersDataProvider__getUpdatedPingStatus", 
    "_ServersDataProvider__onSettingsChanged", 
    "_ServersDataProvider__settingsCore", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getSelectedID", 
    "getSelectedIdx", 
    "getVO", 
    "isColorBlind", 
    "pyGetSelectedIdx", 
    "rebuildList", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "requestItemAtHandler", 
    "resetSelectedIndex", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__checkPingForValidStatus

- Kind: method
- Signature: (incomeStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "incomeStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Kind: method
- Signature: (self, pingStatus, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pingStatus", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._makeVO

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.buildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.isColorBlind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.rebuildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.refreshRandomItems

- Kind: method
- Signature: (self, indexes, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "indexes", 
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.refreshSingleItem

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.requestItemAtHandler

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.resetSelectedIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.setSelectedID

- Kind: method
- Signature: (self, sid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider._INDICATOR_STATUSES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "IGNORED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.servers_data_provider.formatPingStatus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "csisStatus", 
      "isColorBlind", 
      "isSelected", 
      "pingStatus", 
      "pingValue", 
      "useBigSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/formatters/servers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.servers_data_provider.g_preDefinedHosts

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.servers_data_provider.HOST_AVAILABILITY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.PING_STATUSES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__checkPingForValidStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.resetSelectedIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.isColorBlind (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider._INDICATOR_STATUSES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.servers_data_provider — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.Scaleform.daapi.view.servers_data_provider — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.servers_data_provider — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.servers_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.servers_data_provider — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:54Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 84 relationships.
