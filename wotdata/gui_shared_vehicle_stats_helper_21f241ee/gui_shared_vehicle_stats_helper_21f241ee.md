# gui.shared.vehicle_stats_helper runtime API

- Module: gui.shared.vehicle_stats_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:56Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.shared.vehicle_stats_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_VEHICLE_STATS", 
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "getStatTrackersVehicleStats", 
    "typing"
  ]
}

### gui.shared.vehicle_stats_helper.DEFAULT_VEHICLE_STATS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.vehicle_stats_helper.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.shared.vehicle_stats_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

### gui.shared.vehicle_stats_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.vehicle_stats_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.vehicle_stats_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

### gui.shared.vehicle_stats_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.vehicle_stats_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.vehicle_stats_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

### gui.shared.vehicle_stats_helper.getStatTrackersVehicleStats

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.vehicle_stats_helper.IItemsCache — DECLARES_METHOD → gui.shared.vehicle_stats_helper.IItemsCache.fini (Runtime class dictionary)
- gui.shared.vehicle_stats_helper.IItemsCache — DECLARES_METHOD → gui.shared.vehicle_stats_helper.IItemsCache.init (Runtime class dictionary)
- gui.shared.vehicle_stats_helper.IItemsCache — DECLARES_METHOD → gui.shared.vehicle_stats_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.vehicle_stats_helper.IItemsCache — DECLARES_METHOD → gui.shared.vehicle_stats_helper.IItemsCache.update (Runtime class dictionary)
- gui.shared.vehicle_stats_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.vehicle_stats_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.vehicle_stats_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.vehicle_stats_helper.IItemsCache.items (Runtime property descriptor)
- gui.shared.vehicle_stats_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.vehicle_stats_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.vehicle_stats_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.vehicle_stats_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.vehicle_stats_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:56Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
