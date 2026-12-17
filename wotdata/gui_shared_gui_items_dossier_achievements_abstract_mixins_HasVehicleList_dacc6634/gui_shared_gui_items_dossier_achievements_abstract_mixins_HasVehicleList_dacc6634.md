# gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:09Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HasVehiclesList", 
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "nationSortKeyByIndex"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "VehicleData", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_sortKey", 
    "getVehiclesData", 
    "getVehiclesListTitle", 
    "hasVehiclesList", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList._sortKey

- Kind: method
- Signature: (cls, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.hasVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache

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

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache", 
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

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache", 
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

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache", 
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

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache", 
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

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.nationSortKeyByIndex

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 122, 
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

- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:09Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 15 relationships.
