# messenger.MessengerEntry runtime API

- Module: messenger.MessengerEntry
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:16Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### messenger.MessengerEntry

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CurrentPlayerHelper", 
    "GUIDecorator", 
    "IConnectionManager", 
    "MESSENGER_SCOPE", 
    "MessageFiltersChain", 
    "MessengerEntry", 
    "ProtoPluginsDecorator", 
    "StorageDecorator", 
    "absolute_import", 
    "dependency", 
    "g_instance", 
    "g_playerEvents", 
    "g_settings"
  ]
}

### messenger.MessengerEntry.CurrentPlayerHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_CurrentPlayerHelper__setAccountAttrs", 
    "_CurrentPlayerHelper__setClanInfo", 
    "clear", 
    "initCachedData", 
    "initPersonalAccount", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onAvatarShowGUI", 
    "onDisconnected", 
    "playerCtx", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.MessengerEntry.CurrentPlayerHelper._CurrentPlayerHelper__setAccountAttrs

- Kind: method
- Signature: (self, accountAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountAttrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.CurrentPlayerHelper._CurrentPlayerHelper__setClanInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.CurrentPlayerHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.CurrentPlayerHelper.initCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.CurrentPlayerHelper.initPersonalAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.CurrentPlayerHelper.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.CurrentPlayerHelper.onAvatarShowGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.CurrentPlayerHelper.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_GUIDecorator__current", 
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "getEntry", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "setEntry", 
    "show", 
    "switch"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntryDecorator"
  ]
}

### messenger.MessengerEntry.GUIDecorator._GUIDecorator__current

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isCurrentPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

### messenger.MessengerEntry.GUIDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.getEntry

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.handleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.invoke

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.MessengerEntry.GUIDecorator.isFocused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.setEntry

- Kind: method
- Signature: (self, scope, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "entry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.GUIDecorator.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.IConnectionManager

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

### messenger.MessengerEntry.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.IConnectionManager", 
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

### messenger.MessengerEntry.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

### messenger.MessengerEntry.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.MessengerEntry.MessageFiltersChain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MessageFiltersChain__ms_onUserPreferencesUpdated", 
    "_MessageFiltersChain__pc_onAccountAttrsChanged", 
    "fini", 
    "init", 
    "playerCtx"
  ], 
  "bases": [
    "messenger.ext.filters.chain.FiltersChain"
  ]
}

### messenger.MessengerEntry.MessageFiltersChain._MessageFiltersChain__ms_onUserPreferencesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessageFiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessageFiltersChain._MessageFiltersChain__pc_onAccountAttrsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessageFiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessageFiltersChain.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessageFiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessageFiltersChain.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessageFiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_MessengerEntry__cm_onDisconnected", 
    "_MessengerEntry__pe_onAccountBecomeNonPlayer", 
    "_MessengerEntry__pe_onAccountBecomePlayer", 
    "_MessengerEntry__pe_onAccountShowGUI", 
    "_MessengerEntry__pe_onAvatarBecomeNonPlayer", 
    "_MessengerEntry__pe_onAvatarBecomePlayer", 
    "_MessengerEntry__pe_onGuiCacheSyncCompleted", 
    "connectionMgr", 
    "fini", 
    "gui", 
    "init", 
    "onAccountShowGUI", 
    "onAvatarInitGUI", 
    "onAvatarShowGUI", 
    "protos", 
    "storage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__cm_onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountShowGUI

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onGuiCacheSyncCompleted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

### messenger.MessengerEntry.MessengerEntry.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry.onAccountShowGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry.onAvatarInitGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry.onAvatarShowGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.MessengerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/MessengerEntry.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.MessengerEntry.protos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

### messenger.MessengerEntry.MessengerEntry.storage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

### messenger.MessengerEntry.ProtoPluginsDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP", 
    "_invoke", 
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.MessengerEntry.ProtoPluginsDecorator.BW

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

### messenger.MessengerEntry.ProtoPluginsDecorator.BW_CHAT2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

### messenger.MessengerEntry.ProtoPluginsDecorator.MIGRATION

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

### messenger.MessengerEntry.ProtoPluginsDecorator.XMPP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

### messenger.MessengerEntry.ProtoPluginsDecorator._invoke

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.MessengerEntry.ProtoPluginsDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.ProtoPluginsDecorator.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.ProtoPluginsDecorator.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.ProtoPluginsDecorator.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.ProtoPluginsDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.ProtoPluginsDecorator.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.ProtoPluginsDecorator.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.StorageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StorageDecorator__onRead", 
    "clear", 
    "init", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.MessengerEntry.StorageDecorator._StorageDecorator__onRead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.StorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.StorageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.StorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.StorageDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.StorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.StorageDecorator.restoreFromCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.StorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.StorageDecorator.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerEntry.StorageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerEntry.g_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_MessengerEntry__storage", 
      "type": "messenger.storage.descriptor.StorageDecorator"
    }, 
    {
      "name": "_MessengerEntry__msgFiltersChain", 
      "type": "messenger.ext.filters.MessageFiltersChain"
    }, 
    {
      "name": "_MessengerEntry__playerHelper", 
      "type": "messenger.ext.player_helpers.CurrentPlayerHelper"
    }, 
    {
      "name": "_MessengerEntry__protoPlugins", 
      "type": "messenger.proto.ProtoPluginsDecorator"
    }, 
    {
      "name": "_MessengerEntry__gui", 
      "type": "messenger.gui.entry_decorator.GUIDecorator"
    }
  ], 
  "class": "messenger.MessengerEntry.MessengerEntry"
}

### messenger.MessengerEntry.g_playerEvents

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.MessengerEntry.CurrentPlayerHelper — DECLARES_METHOD → messenger.MessengerEntry.CurrentPlayerHelper._CurrentPlayerHelper__setAccountAttrs (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper — DECLARES_METHOD → messenger.MessengerEntry.CurrentPlayerHelper._CurrentPlayerHelper__setClanInfo (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper — DECLARES_METHOD → messenger.MessengerEntry.CurrentPlayerHelper.clear (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper — DECLARES_METHOD → messenger.MessengerEntry.CurrentPlayerHelper.initCachedData (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper — DECLARES_METHOD → messenger.MessengerEntry.CurrentPlayerHelper.initPersonalAccount (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper — DECLARES_METHOD → messenger.MessengerEntry.CurrentPlayerHelper.onAvatarBecomePlayer (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper — DECLARES_METHOD → messenger.MessengerEntry.CurrentPlayerHelper.onAvatarShowGUI (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper — DECLARES_METHOD → messenger.MessengerEntry.CurrentPlayerHelper.onDisconnected (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator._GUIDecorator__current (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.addClientMessage (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.clear (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.close (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.getEntry (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.handleKey (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.init (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.invoke (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.isFocused (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.setEntry (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.show (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_METHOD → messenger.MessengerEntry.GUIDecorator.switch (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator — DECLARES_PROPERTY → messenger.MessengerEntry.GUIDecorator.channelsCtrl (Runtime property descriptor)
- messenger.MessengerEntry.GUIDecorator — INHERITS → messenger.gui.interfaces.IGUIEntryDecorator (Runtime class __bases__)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.disconnect (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.initiateConnection (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.isConnected (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.isDisconnected (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.isStandalone (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.setLastLogin (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_METHOD → messenger.MessengerEntry.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.areaID (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.availableHosts (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.connectionMethod (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.databaseID (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.lastLoginName (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.loginName (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.peripheryID (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.serverUserName (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — DECLARES_PROPERTY → messenger.MessengerEntry.IConnectionManager.url (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.MessageFiltersChain — DECLARES_METHOD → messenger.MessengerEntry.MessageFiltersChain._MessageFiltersChain__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.MessengerEntry.MessageFiltersChain — DECLARES_METHOD → messenger.MessengerEntry.MessageFiltersChain._MessageFiltersChain__pc_onAccountAttrsChanged (Runtime class dictionary)
- messenger.MessengerEntry.MessageFiltersChain — DECLARES_METHOD → messenger.MessengerEntry.MessageFiltersChain.fini (Runtime class dictionary)
- messenger.MessengerEntry.MessageFiltersChain — DECLARES_METHOD → messenger.MessengerEntry.MessageFiltersChain.init (Runtime class dictionary)
- messenger.MessengerEntry.MessageFiltersChain — INHERITS → messenger.ext.filters.chain.FiltersChain (Runtime class __bases__)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry._MessengerEntry__cm_onDisconnected (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountBecomeNonPlayer (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountBecomePlayer (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountShowGUI (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAvatarBecomeNonPlayer (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAvatarBecomePlayer (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onGuiCacheSyncCompleted (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry.fini (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry.init (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry.onAccountShowGUI (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry.onAvatarInitGUI (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_METHOD → messenger.MessengerEntry.MessengerEntry.onAvatarShowGUI (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry — DECLARES_PROPERTY → messenger.MessengerEntry.MessengerEntry.gui (Runtime property descriptor)
- messenger.MessengerEntry.MessengerEntry — DECLARES_PROPERTY → messenger.MessengerEntry.MessengerEntry.protos (Runtime property descriptor)
- messenger.MessengerEntry.MessengerEntry — DECLARES_PROPERTY → messenger.MessengerEntry.MessengerEntry.storage (Runtime property descriptor)
- messenger.MessengerEntry.MessengerEntry — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_METHOD → messenger.MessengerEntry.ProtoPluginsDecorator._invoke (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_METHOD → messenger.MessengerEntry.ProtoPluginsDecorator.clear (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_METHOD → messenger.MessengerEntry.ProtoPluginsDecorator.connect (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_METHOD → messenger.MessengerEntry.ProtoPluginsDecorator.disconnect (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_METHOD → messenger.MessengerEntry.ProtoPluginsDecorator.goToReplay (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_METHOD → messenger.MessengerEntry.ProtoPluginsDecorator.init (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_METHOD → messenger.MessengerEntry.ProtoPluginsDecorator.setFilters (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_METHOD → messenger.MessengerEntry.ProtoPluginsDecorator.view (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_PROPERTY → messenger.MessengerEntry.ProtoPluginsDecorator.BW (Runtime property descriptor)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_PROPERTY → messenger.MessengerEntry.ProtoPluginsDecorator.BW_CHAT2 (Runtime property descriptor)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_PROPERTY → messenger.MessengerEntry.ProtoPluginsDecorator.MIGRATION (Runtime property descriptor)
- messenger.MessengerEntry.ProtoPluginsDecorator — DECLARES_PROPERTY → messenger.MessengerEntry.ProtoPluginsDecorator.XMPP (Runtime property descriptor)
- messenger.MessengerEntry.ProtoPluginsDecorator — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.MessengerEntry.StorageDecorator — DECLARES_METHOD → messenger.MessengerEntry.StorageDecorator._StorageDecorator__onRead (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator — DECLARES_METHOD → messenger.MessengerEntry.StorageDecorator.clear (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator — DECLARES_METHOD → messenger.MessengerEntry.StorageDecorator.init (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator — DECLARES_METHOD → messenger.MessengerEntry.StorageDecorator.restoreFromCache (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator — DECLARES_METHOD → messenger.MessengerEntry.StorageDecorator.switch (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- messenger.MessengerEntry — EXPOSES_RUNTIME_INSTANCE → messenger.MessengerEntry.MessengerEntry (Instance found in module global namespace)
- messenger.MessengerEntry — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:16Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 90 relationships.
