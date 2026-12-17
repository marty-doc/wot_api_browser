# nation_change_helpers.client_nation_change_helper runtime API

- Module: nation_change_helpers.client_nation_change_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:20Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### nation_change_helpers.client_nation_change_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache", 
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

### nation_change_helpers.client_nation_change_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache", 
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
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache", 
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

### nation_change_helpers.client_nation_change_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache", 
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

### nation_change_helpers.client_nation_change_helper.getChangeNationTooltip

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/nation_change_helpers/client_nation_change_helper.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change_helpers.client_nation_change_helper.getValidVehicleCDForNationChange

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/nation_change_helpers/client_nation_change_helper.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change_helpers.client_nation_change_helper.isMainInNationGroup

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change_helpers.client_nation_change_helper.iterVehTypeCDsInNationGroup

- Kind: function
- Signature: (requestVehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "requestVehTypeCD"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change_helpers.client_nation_change_helper.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- 2026-12-17T13:08:20Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 11 relationships.
