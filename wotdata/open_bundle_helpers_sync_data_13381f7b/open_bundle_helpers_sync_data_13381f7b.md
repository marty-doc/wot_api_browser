# open_bundle.helpers.sync_data runtime API

- Module: open_bundle.helpers.sync_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:06Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### open_bundle.helpers.sync_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountSyncData", 
    "OPEN_BUNDLE_PDATA_KEY", 
    "OpenBundleSyncData", 
    "absolute_import", 
    "synchronizeDicts", 
    "typing"
  ]
}

### open_bundle.helpers.sync_data.OPEN_BUNDLE_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.sync_data.OpenBundleSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getTrackedByNameSections", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.sync_data.OpenBundleSyncData.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData"
}

### open_bundle.helpers.sync_data.OpenBundleSyncData.getTrackedByNameSections

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData"
}

### open_bundle.helpers.sync_data.OpenBundleSyncData.update

- Kind: method
- Signature: (self, clientDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData"
}

### open_bundle.helpers.sync_data.synchronizeDicts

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

- open_bundle.helpers.sync_data.OpenBundleSyncData — DECLARES_METHOD → open_bundle.helpers.sync_data.OpenBundleSyncData.clear (Runtime class dictionary)
- open_bundle.helpers.sync_data.OpenBundleSyncData — DECLARES_METHOD → open_bundle.helpers.sync_data.OpenBundleSyncData.getTrackedByNameSections (Runtime class dictionary)
- open_bundle.helpers.sync_data.OpenBundleSyncData — DECLARES_METHOD → open_bundle.helpers.sync_data.OpenBundleSyncData.update (Runtime class dictionary)
- open_bundle.helpers.sync_data.OpenBundleSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.sync_data — IMPORTS → account_helpers.AccountSyncData (Runtime module namespace reference)
- open_bundle.helpers.sync_data — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:06Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
