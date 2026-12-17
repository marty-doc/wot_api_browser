# messenger.gui.Scaleform.channels.bw.factories runtime API

- Module: messenger.gui.Scaleform.channels.bw.factories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:25Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.bw.factories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ChannelsStorage", 
    "IControllerFactory", 
    "LAZY_CHANNEL", 
    "LobbyControllersFactory", 
    "MessengerStorageDescriptor", 
    "absolute_import", 
    "find_criteria", 
    "lobby_controllers"
  ]
}

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage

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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage", 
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

### messenger.gui.Scaleform.channels.bw.factories.IControllerFactory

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

### messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.IControllerFactory", 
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

### messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.IControllerFactory", 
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

### messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.IControllerFactory", 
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

### messenger.gui.Scaleform.channels.bw.factories.LAZY_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory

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

### messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/factories.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/factories.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor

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

### messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor", 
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

- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.IControllerFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.IControllerFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.LAZY_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.LobbyControllersFactory — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.factories.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.factories — IMPORTS → messenger.gui.Scaleform.channels.bw.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.factories — IMPORTS → messenger.proto.bw.find_criteria (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:25Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 22 relationships.
