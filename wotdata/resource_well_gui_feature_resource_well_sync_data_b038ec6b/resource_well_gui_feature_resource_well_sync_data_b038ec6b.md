# resource_well.gui.feature.resource_well_sync_data runtime API

- Module: resource_well.gui.feature.resource_well_sync_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:36Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### resource_well.gui.feature.resource_well_sync_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountSyncData", 
    "Dict", 
    "RESOURCE_WELL_PDATA_KEY", 
    "ResourceWellSyncData", 
    "absolute_import", 
    "synchronizeDicts"
  ]
}

### resource_well.gui.feature.resource_well_sync_data.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### resource_well.gui.feature.resource_well_sync_data.RESOURCE_WELL_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getInitialNumberAmounts", 
    "getReward", 
    "getSeason", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getInitialNumberAmounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.update

- Kind: method
- Signature: (self, clientDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

### resource_well.gui.feature.resource_well_sync_data.synchronizeDicts

- Kind: function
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

- resource_well.gui.feature.resource_well_sync_data.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- resource_well.gui.feature.resource_well_sync_data.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.clear (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getBalance (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getInitialNumberAmounts (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getReward (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getSeason (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.update (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource_well_sync_data — IMPORTS → account_helpers.AccountSyncData (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:36Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
