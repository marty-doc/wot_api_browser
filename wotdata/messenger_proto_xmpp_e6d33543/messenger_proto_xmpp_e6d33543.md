# messenger.proto.xmpp runtime API

- Module: messenger.proto.xmpp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:02Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "XmppCooldownManager", 
    "XmppPlugin", 
    "XmppServerSettings", 
    "absolute_import", 
    "connection", 
    "contacts", 
    "decorators", 
    "entities", 
    "errors", 
    "extensions", 
    "find_criteria", 
    "gloox_constants", 
    "gloox_wrapper", 
    "jid", 
    "log_output", 
    "logger", 
    "messages", 
    "plugin", 
    "resources", 
    "spa_requesters", 
    "wrappers", 
    "xmpp_clan_listener", 
    "xmpp_constants", 
    "xmpp_items", 
    "xmpp_limits", 
    "xmpp_string_grep", 
    "xmpp_string_utils"
  ]
}

### messenger.proto.xmpp.XmppPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_XmppPlugin__clanListener", 
    "_XmppPlugin__clearClanListener", 
    "_XmppPlugin__client", 
    "_XmppPlugin__connection", 
    "_XmppPlugin__contacts", 
    "_XmppPlugin__finiClientEnv", 
    "_XmppPlugin__getClanListener", 
    "_XmppPlugin__initClientEnv", 
    "_XmppPlugin__isClientInited", 
    "_XmppPlugin__logger", 
    "_XmppPlugin__messages", 
    "_XmppPlugin__nicknameResolver", 
    "clanListener", 
    "clear", 
    "client", 
    "connect", 
    "contacts", 
    "disconnect", 
    "init", 
    "isConnected", 
    "logger", 
    "messages", 
    "nicknames", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.xmpp.XmppPlugin._XmppPlugin__clearClanListener

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin._XmppPlugin__finiClientEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin._XmppPlugin__getClanListener

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin._XmppPlugin__initClientEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin.clanListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

### messenger.proto.xmpp.XmppPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

### messenger.proto.xmpp.XmppPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin.contacts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

### messenger.proto.xmpp.XmppPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin.logger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

### messenger.proto.xmpp.XmppPlugin.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

### messenger.proto.xmpp.XmppPlugin.nicknames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppPlugin"
}

### messenger.proto.xmpp.XmppPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "altConnections", 
    "boshConnections", 
    "clear", 
    "connections", 
    "domain", 
    "enabled", 
    "getChannelByType", 
    "getConnectionsIterator", 
    "getFullJID", 
    "isEnabled", 
    "isMucServiceAllowed", 
    "mucServices", 
    "port", 
    "resource", 
    "update", 
    "userRoomsService"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.xmpp.XmppServerSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.getChannelByType

- Kind: method
- Signature: (self, channelType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.getConnectionsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.getFullJID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.isMucServiceAllowed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "service", 
      "hostname"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.userRoomsService

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppServerSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin._XmppPlugin__clearClanListener (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin._XmppPlugin__finiClientEnv (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin._XmppPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin._XmppPlugin__initClientEnv (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin.connect (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin.init (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.XmppPlugin.view (Runtime class dictionary)
- messenger.proto.xmpp.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.XmppPlugin.clanListener (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.XmppPlugin.client (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.XmppPlugin.contacts (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.XmppPlugin.logger (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.XmppPlugin.messages (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.XmppPlugin.nicknames (Runtime property descriptor)
- messenger.proto.xmpp.XmppPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.getChannelByType (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.getConnectionsIterator (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.getFullJID (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.isMucServiceAllowed (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.update (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings — DECLARES_PROPERTY → messenger.proto.xmpp.XmppServerSettings.userRoomsService (Runtime property descriptor)
- messenger.proto.xmpp.XmppServerSettings — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.XmppCooldownManager (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.connection (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.contacts (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.decorators (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.extensions (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.find_criteria (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.gloox_constants (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.gloox_wrapper (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.jid (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.log_output (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.logger (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.messages (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.plugin (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.resources (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.spa_requesters (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.wrappers (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.xmpp_clan_listener (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.xmpp_constants (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.xmpp_items (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.xmpp_limits (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.xmpp_string_grep (Runtime module namespace reference)
- messenger.proto.xmpp — IMPORTS → messenger.proto.xmpp.xmpp_string_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:02Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 51 relationships.
