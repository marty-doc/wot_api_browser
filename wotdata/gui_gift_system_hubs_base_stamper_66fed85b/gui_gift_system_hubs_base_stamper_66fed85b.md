# gui.gift_system.hubs.base.stamper runtime API

- Module: gui.gift_system.hubs.base.stamper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:46:41Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.base.stamper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseHubSubsystem", 
    "GiftEventBaseStamper", 
    "IGiftEventStamper", 
    "IItemsCache", 
    "dependency", 
    "g_clientUpdateManager", 
    "typing"
  ]
}

### gui.gift_system.hubs.base.stamper.BaseHubSubsystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_settings", 
    "destroy", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.base.stamper.BaseHubSubsystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.BaseHubSubsystem"
}

### gui.gift_system.hubs.base.stamper.BaseHubSubsystem.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.BaseHubSubsystem"
}

### gui.gift_system.hubs.base.stamper.BaseHubSubsystem.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.BaseHubSubsystem"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_GiftEventBaseStamper__initBalanceWatchers", 
    "_GiftEventBaseStamper__isBalanceAvailable", 
    "_GiftEventBaseStamper__itemsCache", 
    "_GiftEventBaseStamper__notifyGiftEventHub", 
    "_GiftEventBaseStamper__onItemsSyncCompleted", 
    "_GiftEventBaseStamper__updateBalanceAvailability", 
    "_GiftEventBaseStamper__updateBalanceContent", 
    "_GiftEventBaseStamper__updateCallback", 
    "_GiftEventBaseStamper__wasBalanceAvailable", 
    "_STAMPS", 
    "_isNotificationsEnabled", 
    "destroy", 
    "getStampCount", 
    "isBalanceAvailable", 
    "wasBalanceAvailable"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
  ]
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability

- Kind: method
- Signature: (self, isAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent

- Kind: method
- Signature: (self, entitlementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._isNotificationsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.getStampCount

- Kind: method
- Signature: (self, stampName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.isBalanceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.wasBalanceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

### gui.gift_system.hubs.base.stamper.IGiftEventStamper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getStampCount", 
    "isBalanceAvailable", 
    "wasBalanceAvailable"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
  ]
}

### gui.gift_system.hubs.base.stamper.IGiftEventStamper.getStampCount

- Kind: method
- Signature: (self, stampName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
}

### gui.gift_system.hubs.base.stamper.IGiftEventStamper.isBalanceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
}

### gui.gift_system.hubs.base.stamper.IGiftEventStamper.wasBalanceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
}

### gui.gift_system.hubs.base.stamper.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.gift_system.hubs.base.stamper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

### gui.gift_system.hubs.base.stamper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

### gui.gift_system.hubs.base.stamper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

### gui.gift_system.hubs.base.stamper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

### gui.gift_system.hubs.base.stamper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

### gui.gift_system.hubs.base.stamper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

### gui.gift_system.hubs.base.stamper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

### gui.gift_system.hubs.base.stamper.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.gift_system.hubs.base.stamper.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.BaseHubSubsystem.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.BaseHubSubsystem.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.BaseHubSubsystem.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.BaseHubSubsystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._isNotificationsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.getStampCount (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.isBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.wasBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper — INHERITS → gui.gift_system.hubs.base.stamper.IGiftEventStamper (Runtime class __bases__)
- gui.gift_system.hubs.base.stamper.IGiftEventStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.IGiftEventStamper.getStampCount (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IGiftEventStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.IGiftEventStamper.isBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IGiftEventStamper — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.IGiftEventStamper.wasBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IGiftEventStamper — INHERITS → gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.base.stamper.IItemsCache — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.IItemsCache.fini (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IItemsCache — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.IItemsCache.init (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IItemsCache — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IItemsCache — DECLARES_METHOD → gui.gift_system.hubs.base.stamper.IItemsCache.update (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IItemsCache — DECLARES_PROPERTY → gui.gift_system.hubs.base.stamper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.gift_system.hubs.base.stamper.IItemsCache — DECLARES_PROPERTY → gui.gift_system.hubs.base.stamper.IItemsCache.items (Runtime property descriptor)
- gui.gift_system.hubs.base.stamper.IItemsCache — DECLARES_PROPERTY → gui.gift_system.hubs.base.stamper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.gift_system.hubs.base.stamper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.gift_system.hubs.base.stamper — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.gift_system.hubs.base.stamper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.gift_system.hubs.base.stamper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:41Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 30 relationships.
