# nation_change_helpers.client_nation_change_helper runtime API

- Module: nation_change_helpers.client_nation_change_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:41Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### nation_change_helpers.client_nation_change_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "IItemsCache", 
    "R", 
    "_getItem", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getChangeNationTooltip", 
    "getValidVehicleCDForNationChange", 
    "isMainInNationGroup", 
    "iterVehTypeCDsInNationGroup", 
    "makeTooltip", 
    "typing"
  ]
}

### nation_change_helpers.client_nation_change_helper.IItemsCache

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

### nation_change_helpers.client_nation_change_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

### nation_change_helpers.client_nation_change_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

### nation_change_helpers.client_nation_change_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

### nation_change_helpers.client_nation_change_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

### nation_change_helpers.client_nation_change_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

### nation_change_helpers.client_nation_change_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

### nation_change_helpers.client_nation_change_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

### nation_change_helpers.client_nation_change_helper._getItem

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change_helpers.client_nation_change_helper.getChangeNationTooltip

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change_helpers.client_nation_change_helper.getValidVehicleCDForNationChange

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change_helpers.client_nation_change_helper.isMainInNationGroup

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change_helpers.client_nation_change_helper.iterVehTypeCDsInNationGroup

- Kind: function
- Signature: (requestVehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change_helpers.client_nation_change_helper.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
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

- nation_change_helpers.client_nation_change_helper.IItemsCache — DECLARES_METHOD → nation_change_helpers.client_nation_change_helper.IItemsCache.fini (Runtime class dictionary)
- nation_change_helpers.client_nation_change_helper.IItemsCache — DECLARES_METHOD → nation_change_helpers.client_nation_change_helper.IItemsCache.init (Runtime class dictionary)
- nation_change_helpers.client_nation_change_helper.IItemsCache — DECLARES_METHOD → nation_change_helpers.client_nation_change_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- nation_change_helpers.client_nation_change_helper.IItemsCache — DECLARES_METHOD → nation_change_helpers.client_nation_change_helper.IItemsCache.update (Runtime class dictionary)
- nation_change_helpers.client_nation_change_helper.IItemsCache — DECLARES_PROPERTY → nation_change_helpers.client_nation_change_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- nation_change_helpers.client_nation_change_helper.IItemsCache — DECLARES_PROPERTY → nation_change_helpers.client_nation_change_helper.IItemsCache.items (Runtime property descriptor)
- nation_change_helpers.client_nation_change_helper.IItemsCache — DECLARES_PROPERTY → nation_change_helpers.client_nation_change_helper.IItemsCache.waitForSync (Runtime property descriptor)
- nation_change_helpers.client_nation_change_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- nation_change_helpers.client_nation_change_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- nation_change_helpers.client_nation_change_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- nation_change_helpers.client_nation_change_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:41Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 11 relationships.
