# gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:34:49Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "FiltrableInventoryCategoryByVehicleTabView", 
    "ItemsWithVehicleFilterTabViewMeta", 
    "absolute_import", 
    "events", 
    "makeVehicleVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FiltrableInventoryCategoryByVehicleTabView__makeVehicleVO", 
    "_FiltrableInventoryCategoryByVehicleTabView__onVehicleSelected", 
    "_dispose", 
    "_initFilter", 
    "_parseLoadedFilters", 
    "_populate", 
    "_prepareDataForFilterSaving", 
    "_shouldShowCounter", 
    "resetFilter", 
    "resetVehicleFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._FiltrableInventoryCategoryByVehicleTabView__makeVehicleVO

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._FiltrableInventoryCategoryByVehicleTabView__onVehicleSelected

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._initFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._parseLoadedFilters

- Kind: method
- Signature: (self, filterDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._prepareDataForFilterSaving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._shouldShowCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView.resetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView.resetVehicleFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_vehicle.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_initVehicleFilterS", 
    "as_updateVehicleFilterButtonS", 
    "resetVehicleFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta.as_initVehicleFilterS

- Kind: method
- Signature: (self, vehicleFilterVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleFilterVO"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ItemsWithVehicleFilterTabViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta.as_updateVehicleFilterButtonS

- Kind: method
- Signature: (self, vehicleFilterVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleFilterVO"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ItemsWithVehicleFilterTabViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta.resetVehicleFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ItemsWithVehicleFilterTabViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.makeVehicleVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicle", 
      "levelsRange", 
      "vehicleTypes", 
      "isCurrentPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/vo_converters.py", 
    "first_line": 143, 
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

- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._FiltrableInventoryCategoryByVehicleTabView__makeVehicleVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._FiltrableInventoryCategoryByVehicleTabView__onVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._parseLoadedFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._prepareDataForFilterSaving (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView._shouldShowCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView.resetVehicleFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView — INHERITS → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta.as_initVehicleFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta.as_updateVehicleFilterButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta.resetVehicleFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.ItemsWithVehicleFilterTabViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:34:49Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
