# gui.impl.lobby.page.server_info_presenter runtime API

- Module: gui.impl.lobby.page.server_info_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:34Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.server_info_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ColorBlindMode", 
    "IConnectionManager", 
    "ISettingsCore", 
    "PING_STATUSES", 
    "PingStatus", 
    "ServerInfoModel", 
    "ServerInfoPresenter", 
    "ViewComponent", 
    "_GUI_PING_STATUS", 
    "absolute_import", 
    "dependency", 
    "g_preDefinedHosts", 
    "settings_constants"
  ]
}

### gui.impl.lobby.page.server_info_presenter.ColorBlindMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "PROTANOPIA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager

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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager", 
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

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

### gui.impl.lobby.page.server_info_presenter.ISettingsCore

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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore", 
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

### gui.impl.lobby.page.server_info_presenter.PING_STATUSES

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

### gui.impl.lobby.page.server_info_presenter.PingStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "NORM", 
    "REQUESTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getColorBlind", 
    "getServerName", 
    "getStatus", 
    "setColorBlind", 
    "setServerName", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/server_info_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/server_info_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getServerName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/server_info_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/server_info_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setColorBlind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/server_info_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setServerName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/server_info_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/server_info_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ServerInfoPresenter__connectionMgr", 
    "_ServerInfoPresenter__onServersUpdate", 
    "_ServerInfoPresenter__settingsCore", 
    "_ServerInfoPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getColorBlindMode", 
    "_getEvents", 
    "_onLoading", 
    "_setColorblindSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._ServerInfoPresenter__onServersUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._ServerInfoPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._getColorBlindMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._setColorblindSettings

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.server_info_presenter.g_preDefinedHosts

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

- gui.impl.lobby.page.server_info_presenter.ColorBlindMode — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.disconnect (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.isConnected (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.areaID (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.databaseID (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.loginName (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.IConnectionManager.url (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.PING_STATUSES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.PingStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getColorBlind (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getServerName (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setColorBlind (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setServerName (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._ServerInfoPresenter__onServersUpdate (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._ServerInfoPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._getColorBlindMode (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._setColorblindSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.server_info_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.server_info_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.impl.lobby.page.server_info_presenter — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.impl.lobby.page.server_info_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:34Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 89 relationships.
