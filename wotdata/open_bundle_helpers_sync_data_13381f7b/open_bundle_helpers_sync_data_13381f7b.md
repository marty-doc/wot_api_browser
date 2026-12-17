# open_bundle.helpers.sync_data runtime API

- Module: open_bundle.helpers.sync_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:57Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### open_bundle.helpers.sync_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 3, 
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
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/sync_data.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.sync_data.OpenBundleSyncData.getTrackedByNameSections

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/sync_data.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.sync_data.OpenBundleSyncData.update

- Kind: method
- Signature: (self, clientDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/sync_data.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.sync_data.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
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

- open_bundle.helpers.sync_data.OpenBundleSyncData — DECLARES_METHOD → open_bundle.helpers.sync_data.OpenBundleSyncData.clear (Runtime class dictionary)
- open_bundle.helpers.sync_data.OpenBundleSyncData — DECLARES_METHOD → open_bundle.helpers.sync_data.OpenBundleSyncData.getTrackedByNameSections (Runtime class dictionary)
- open_bundle.helpers.sync_data.OpenBundleSyncData — DECLARES_METHOD → open_bundle.helpers.sync_data.OpenBundleSyncData.update (Runtime class dictionary)
- open_bundle.helpers.sync_data.OpenBundleSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.sync_data — IMPORTS → account_helpers.AccountSyncData (Runtime module namespace reference)
- open_bundle.helpers.sync_data — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:57Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
