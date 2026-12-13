# gui.impl.lobby.container_views.base.context runtime API

- Module: gui.impl.lobby.container_views.base.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:28Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.impl.lobby.container_views.base.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ContextBase", 
    "IItemsCache", 
    "TankmanContext", 
    "dependency"
  ]
}

### gui.impl.lobby.container_views.base.context.ContextBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "itemsCache", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.container_views.base.context.ContextBase.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.context.ContextBase"
}

### gui.impl.lobby.container_views.base.context.IItemsCache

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

### gui.impl.lobby.container_views.base.context.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

### gui.impl.lobby.container_views.base.context.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

### gui.impl.lobby.container_views.base.context.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

### gui.impl.lobby.container_views.base.context.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

### gui.impl.lobby.container_views.base.context.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

### gui.impl.lobby.container_views.base.context.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

### gui.impl.lobby.container_views.base.context.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

### gui.impl.lobby.container_views.base.context.TankmanContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_tankman", 
    "_tankmanCurrentVehicle", 
    "_tankmanID", 
    "_tankmanNativeVehicle", 
    "tankman", 
    "tankmanID", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.ContextBase"
  ]
}

### gui.impl.lobby.container_views.base.context.TankmanContext.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.TankmanContext"
}

### gui.impl.lobby.container_views.base.context.TankmanContext.tankmanID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.TankmanContext"
}

### gui.impl.lobby.container_views.base.context.TankmanContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.context.TankmanContext"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.container_views.base.context.ContextBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.context.ContextBase.update (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.ContextBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.context.IItemsCache — DECLARES_METHOD → gui.impl.lobby.container_views.base.context.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.IItemsCache — DECLARES_METHOD → gui.impl.lobby.container_views.base.context.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.IItemsCache — DECLARES_METHOD → gui.impl.lobby.container_views.base.context.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.IItemsCache — DECLARES_METHOD → gui.impl.lobby.container_views.base.context.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.context.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.context.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.context.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.container_views.base.context.TankmanContext — DECLARES_METHOD → gui.impl.lobby.container_views.base.context.TankmanContext.update (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.TankmanContext — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.context.TankmanContext.tankman (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.TankmanContext — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.context.TankmanContext.tankmanID (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.TankmanContext — INHERITS → gui.impl.lobby.container_views.base.context.ContextBase (Runtime class __bases__)
- gui.impl.lobby.container_views.base.context — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:24Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
