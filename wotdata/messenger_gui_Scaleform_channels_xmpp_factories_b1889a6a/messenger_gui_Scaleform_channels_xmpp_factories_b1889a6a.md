# messenger.gui.Scaleform.channels.xmpp.factories runtime API

- Module: messenger.gui.Scaleform.channels.xmpp.factories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:33Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.xmpp.factories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ChannelsStorage", 
    "IControllerFactory", 
    "LobbyControllersFactory", 
    "MESSAGE_TYPE", 
    "MessengerStorageDescriptor", 
    "absolute_import", 
    "find_criteria", 
    "lobby_controllers"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "clear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "factory", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/factories.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/factories.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.factories.MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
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

- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.IControllerFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.LobbyControllersFactory — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.factories.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.factories — IMPORTS → messenger.gui.Scaleform.channels.xmpp.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.xmpp.factories — IMPORTS → messenger.proto.xmpp.find_criteria (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:33Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 22 relationships.
