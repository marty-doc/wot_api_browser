# messenger.gui.Scaleform.channels runtime API

- Module: messenger.gui.Scaleform.channels
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:10Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BattleControllers", 
    "ChannelsStorage", 
    "ControllersCollection", 
    "IControllersCollection", 
    "LAZY_CHANNEL", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LobbyControllers", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "absolute_import", 
    "bw", 
    "bw_chat2", 
    "chat_shared", 
    "g_messengerEvents", 
    "g_settings", 
    "layout", 
    "viewvalues", 
    "xmpp"
  ]
}

### messenger.gui.Scaleform.channels.BattleControllers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initController"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.ControllersCollection"
  ]
}

### messenger.gui.Scaleform.channels.BattleControllers._initController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.BattleControllers"
}

### messenger.gui.Scaleform.channels.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### messenger.gui.Scaleform.channels.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.ControllersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ControllersCollection__ce_onChannelDestroyed", 
    "_ControllersCollection__ce_onChannelInited", 
    "_addController", 
    "_addListeners", 
    "_initController", 
    "_removeController", 
    "_removeListener", 
    "channelsStorage", 
    "clear", 
    "factory", 
    "getController", 
    "getControllerByCriteria", 
    "getControllersIterator", 
    "hasController", 
    "init", 
    "removeControllers"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllersCollection"
  ]
}

### messenger.gui.Scaleform.channels.ControllersCollection._ControllersCollection__ce_onChannelDestroyed

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection._ControllersCollection__ce_onChannelInited

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection._addController

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection._initController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection._removeController

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection._removeListener

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection.getController

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection.getControllerByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection.getControllersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection.hasController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.ControllersCollection.removeControllers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.ControllersCollection"
}

### messenger.gui.Scaleform.channels.IControllersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getControllerByCriteria", 
    "getControllersIterator", 
    "hasController", 
    "removeControllers"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

### messenger.gui.Scaleform.channels.IControllersCollection.getController

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

### messenger.gui.Scaleform.channels.IControllersCollection.getControllerByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

### messenger.gui.Scaleform.channels.IControllersCollection.getControllersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

### messenger.gui.Scaleform.channels.IControllersCollection.hasController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

### messenger.gui.Scaleform.channels.IControllersCollection.removeControllers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.IControllersCollection"
}

### messenger.gui.Scaleform.channels.LAZY_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### messenger.gui.Scaleform.channels.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.channels.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.channels.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.channels.LobbyControllers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "factory"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.ControllersCollection"
  ]
}

### messenger.gui.Scaleform.channels.LobbyControllers.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.LobbyControllers"
}

### messenger.gui.Scaleform.channels.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### messenger.gui.Scaleform.channels.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.MessengerStorageDescriptor"
}

### messenger.gui.Scaleform.channels.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.XMPP_MUC_CHANNEL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.channels.BattleControllers — DECLARES_METHOD → messenger.gui.Scaleform.channels.BattleControllers._initController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.BattleControllers — INHERITS → messenger.gui.Scaleform.channels.ControllersCollection (Runtime class __bases__)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection._ControllersCollection__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection._ControllersCollection__ce_onChannelInited (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection._addController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection._initController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection._removeController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection._removeListener (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection.getController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection.getControllerByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection.getControllersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection.hasController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.ControllersCollection.removeControllers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.ControllersCollection — INHERITS → messenger.gui.interfaces.IControllersCollection (Runtime class __bases__)
- messenger.gui.Scaleform.channels.IControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.IControllersCollection.getController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.IControllersCollection.getControllerByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.IControllersCollection.getControllersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.IControllersCollection.hasController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection — DECLARES_METHOD → messenger.gui.Scaleform.channels.IControllersCollection.removeControllers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.IControllersCollection — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.LAZY_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.LobbyControllers — DECLARES_METHOD → messenger.gui.Scaleform.channels.LobbyControllers.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.LobbyControllers — INHERITS → messenger.gui.Scaleform.channels.ControllersCollection (Runtime class __bases__)
- messenger.gui.Scaleform.channels.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.channels.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.XMPP_MUC_CHANNEL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels — IMPORTS → chat_shared (Runtime module namespace reference)
- messenger.gui.Scaleform.channels — IMPORTS → messenger.gui.Scaleform.channels.bw (Runtime module namespace reference)
- messenger.gui.Scaleform.channels — IMPORTS → messenger.gui.Scaleform.channels.bw_chat2 (Runtime module namespace reference)
- messenger.gui.Scaleform.channels — IMPORTS → messenger.gui.Scaleform.channels.layout (Runtime module namespace reference)
- messenger.gui.Scaleform.channels — IMPORTS → messenger.gui.Scaleform.channels.xmpp (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:10Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 46 relationships.
