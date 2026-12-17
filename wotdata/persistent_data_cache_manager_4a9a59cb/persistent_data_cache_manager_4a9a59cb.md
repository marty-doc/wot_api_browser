# persistent_data_cache.manager runtime API

- Module: persistent_data_cache.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:12Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### persistent_data_cache.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "ClientForceCreatingPDCManager", 
    "ExitCode", 
    "ForceCreatingPDCManager", 
    "absolute_import", 
    "wg_async"
  ]
}

### persistent_data_cache.manager.ClientForceCreatingPDCManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_start"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.ForceCreatingPDCManager"
  ]
}

### persistent_data_cache.manager.ClientForceCreatingPDCManager._start

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.manager.ClientForceCreatingPDCManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache.manager.ExitCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FAILED", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### persistent_data_cache.manager.ForceCreatingPDCManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_loadData"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.DefaultPDCManager"
  ]
}

### persistent_data_cache.manager.ForceCreatingPDCManager._loadData

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.manager.ForceCreatingPDCManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/manager.py", 
    "first_line": 119, 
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

- persistent_data_cache.manager.ClientForceCreatingPDCManager — DECLARES_METHOD → persistent_data_cache.manager.ClientForceCreatingPDCManager._start (Runtime class dictionary)
- persistent_data_cache.manager.ClientForceCreatingPDCManager — INHERITS → persistent_data_cache_common.manager.ForceCreatingPDCManager (Runtime class __bases__)
- persistent_data_cache.manager.ExitCode — INHERITS → enum.IntEnum (Runtime class __bases__)
- persistent_data_cache.manager.ForceCreatingPDCManager — DECLARES_METHOD → persistent_data_cache.manager.ForceCreatingPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache.manager.ForceCreatingPDCManager — INHERITS → persistent_data_cache_common.manager.DefaultPDCManager (Runtime class __bases__)
- persistent_data_cache.manager — IMPORTS → BigWorld (Runtime module namespace reference)
- persistent_data_cache.manager — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:12Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
