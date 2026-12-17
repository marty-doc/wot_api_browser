# gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:45Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FiltrableInventoryCategoryByTypeTabView", 
    "ItemsWithVehicleFilterTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_FiltrableInventoryCategoryByTypeTabView__loadFilters", 
    "_FiltrableInventoryCategoryByTypeTabView__onCacheResync", 
    "_FiltrableInventoryCategoryByTypeTabView__saveFilters", 
    "_FiltrableInventoryCategoryByTypeTabView__updateFilterCounter", 
    "_FiltrableInventoryCategoryByTypeTabView__updateScreen", 
    "_FiltrableInventoryCategoryByTypeTabView__updateUI", 
    "_buildItems", 
    "_dispose", 
    "_getClientSectionKey", 
    "_getFilteredCriteria", 
    "_getInitFilterItems", 
    "_getItemSortKey", 
    "_getTypeFilters", 
    "_getVO", 
    "_getVoList", 
    "_initFilter", 
    "_parseLoadedFilters", 
    "_populate", 
    "_prepareDataForFilterSaving", 
    "_shouldShowCounter", 
    "containItemType", 
    "filterItems", 
    "onFiltersChange", 
    "resetFilter", 
    "sellItem", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ItemsWithTypeFilterTabViewMeta.ItemsWithTypeFilterTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__loadFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__onCacheResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__saveFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateFilterCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._buildItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getClientSectionKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getFilteredCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getInitFilterItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getItemSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getTypeFilters

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getVoList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._initFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._parseLoadedFilters

- Kind: method
- Signature: (self, filterDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._prepareDataForFilterSaving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._shouldShowCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.containItemType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.onFiltersChange

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.resetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.sellItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta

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

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta.as_initVehicleFilterS

- Kind: method
- Signature: (self, vehicleFilterVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta", 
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

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta.as_updateVehicleFilterButtonS

- Kind: method
- Signature: (self, vehicleFilterVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta", 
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

### gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta.resetVehicleFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__loadFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__saveFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateFilterCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getClientSectionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getInitFilterItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getTypeFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._parseLoadedFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._prepareDataForFilterSaving (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView._shouldShowCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.containItemType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.onFiltersChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.FiltrableInventoryCategoryByTypeTabView — INHERITS → gui.Scaleform.daapi.view.meta.ItemsWithTypeFilterTabViewMeta.ItemsWithTypeFilterTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta.as_initVehicleFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta.as_updateVehicleFilterButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta.resetVehicleFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ItemsWithVehicleFilterTabViewMeta.ItemsWithVehicleFilterTabViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:45Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.
