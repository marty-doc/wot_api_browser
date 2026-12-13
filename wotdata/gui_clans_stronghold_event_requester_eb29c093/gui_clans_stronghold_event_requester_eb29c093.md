# gui.clans.stronghold_event_requester runtime API

- Module: gui.clans.stronghold_event_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:47Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.clans.stronghold_event_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "Event", 
    "FrozenVehiclesConstants", 
    "FrozenVehiclesRequester", 
    "IReactiveCommunicationService", 
    "Subscription", 
    "_logger", 
    "defaultdict", 
    "dependency", 
    "g_clanCache", 
    "getStrongholdEventEnabled", 
    "json", 
    "logging", 
    "typing", 
    "wg_async"
  ]
}

### gui.clans.stronghold_event_requester.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.stronghold_event_requester.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

### gui.clans.stronghold_event_requester.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

### gui.clans.stronghold_event_requester.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

### gui.clans.stronghold_event_requester.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

### gui.clans.stronghold_event_requester.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

### gui.clans.stronghold_event_requester.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.CONST_CONTAINER"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_VEHICLES_FROZEN", 
    "E_SPARE_PARTS_CHANGED", 
    "E_VEHICLE_FREEZE", 
    "E_VEHICLE_FREEZE_ALL", 
    "E_VEHICLE_UNFREEZE", 
    "E_VEHICLE_UNFREEZE_ALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_FrozenVehiclesRequester__RCService", 
    "_FrozenVehiclesRequester__cache", 
    "_FrozenVehiclesRequester__clearSubscription", 
    "_FrozenVehiclesRequester__defaultCache", 
    "_FrozenVehiclesRequester__eventsManager", 
    "_FrozenVehiclesRequester__getChannelName", 
    "_FrozenVehiclesRequester__isStarted", 
    "_FrozenVehiclesRequester__onClosed", 
    "_FrozenVehiclesRequester__subscribe", 
    "_FrozenVehiclesRequester__subscription", 
    "_onMessage", 
    "canStart", 
    "getCache", 
    "getFrozenVehicles", 
    "getSparePartsBalance", 
    "getUnfreezePrice", 
    "isCacheEmpty", 
    "isStarted", 
    "onUpdated", 
    "removeFromFrozenVehicle", 
    "setInitialDataAndStart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__clearSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__defaultCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__getChannelName

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__onClosed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__subscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester._onMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.canStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getFrozenVehicles

- Kind: method
- Signature: (self, spaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getSparePartsBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getUnfreezePrice

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.isCacheEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.removeFromFrozenVehicle

- Kind: method
- Signature: (self, playerSpaID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.setInitialDataAndStart

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.FrozenVehiclesRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.FrozenVehiclesRequester"
}

### gui.clans.stronghold_event_requester.IReactiveCommunicationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onChannelClosed", 
    "onChannelMessage", 
    "onSubscriptionClosed", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.subscribeToChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

### gui.clans.stronghold_event_requester.IReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.IReactiveCommunicationService"
}

### gui.clans.stronghold_event_requester.Subscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Subscription__channel", 
    "_Subscription__em", 
    "channel", 
    "clear", 
    "onClosed", 
    "onMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.stronghold_event_requester.Subscription.channel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.stronghold_event_requester.Subscription"
}

### gui.clans.stronghold_event_requester.Subscription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.stronghold_event_requester.Subscription"
}

### gui.clans.stronghold_event_requester._logger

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

### gui.clans.stronghold_event_requester.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.clans.stronghold_event_requester.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.clans.stronghold_event_requester.getStrongholdEventEnabled

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.clans.stronghold_event_requester.CONST_CONTAINER — DECLARES_METHOD → gui.clans.stronghold_event_requester.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER — DECLARES_METHOD → gui.clans.stronghold_event_requester.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER — DECLARES_METHOD → gui.clans.stronghold_event_requester.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER — DECLARES_METHOD → gui.clans.stronghold_event_requester.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER — DECLARES_METHOD → gui.clans.stronghold_event_requester.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER — DECLARES_METHOD → gui.clans.stronghold_event_requester.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.stronghold_event_requester.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.stronghold_event_requester.FrozenVehiclesConstants — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__clearSubscription (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__defaultCache (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__getChannelName (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__onClosed (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester._FrozenVehiclesRequester__subscribe (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester._onMessage (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getCache (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getFrozenVehicles (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getSparePartsBalance (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.getUnfreezePrice (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.isCacheEmpty (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.removeFromFrozenVehicle (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.setInitialDataAndStart (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.start (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_METHOD → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.stop (Runtime class dictionary)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_PROPERTY → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.canStart (Runtime property descriptor)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — DECLARES_PROPERTY → gui.clans.stronghold_event_requester.FrozenVehiclesRequester.isStarted (Runtime property descriptor)
- gui.clans.stronghold_event_requester.FrozenVehiclesRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService — DECLARES_METHOD → gui.clans.stronghold_event_requester.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService — DECLARES_METHOD → gui.clans.stronghold_event_requester.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService — DECLARES_METHOD → gui.clans.stronghold_event_requester.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService — DECLARES_METHOD → gui.clans.stronghold_event_requester.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService — DECLARES_METHOD → gui.clans.stronghold_event_requester.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService — DECLARES_PROPERTY → gui.clans.stronghold_event_requester.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- gui.clans.stronghold_event_requester.IReactiveCommunicationService — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.clans.stronghold_event_requester.Subscription — DECLARES_METHOD → gui.clans.stronghold_event_requester.Subscription.clear (Runtime class dictionary)
- gui.clans.stronghold_event_requester.Subscription — DECLARES_PROPERTY → gui.clans.stronghold_event_requester.Subscription.channel (Runtime property descriptor)
- gui.clans.stronghold_event_requester.Subscription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.stronghold_event_requester.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.clans.stronghold_event_requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.clans.stronghold_event_requester — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.clans.stronghold_event_requester — IMPORTS → Event (Runtime module namespace reference)
- gui.clans.stronghold_event_requester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.clans.stronghold_event_requester — IMPORTS → json (Runtime module namespace reference)
- gui.clans.stronghold_event_requester — IMPORTS → logging (Runtime module namespace reference)
- gui.clans.stronghold_event_requester — IMPORTS → typing (Runtime module namespace reference)
- gui.clans.stronghold_event_requester — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:52Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 45 relationships.
- 2026-12-13T12:19:47Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 45 relationships.
