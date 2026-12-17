# gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base runtime API

- Module: gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:45Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "GUI_NATIONS_ORDER_INDEX_REVERSED", 
    "SortableDAAPIDataProvider", 
    "VEHICLE_TYPES_ORDER_INDICES_REVERSED", 
    "VehicleSelectPopoverBase", 
    "VehicleSelectPopoverMeta", 
    "VehiclesDataProvider", 
    "absolute_import", 
    "nations", 
    "sortByFields", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_initDP", 
    "_updateSortField", 
    "onWindowClose", 
    "setVehicleSelected"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase._initDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase._updateSortField

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase.setVehicleSelected

- Kind: method
- Signature: (self, dbID, autoClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "autoClose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addButtonClicked", 
    "applyFilters", 
    "as_getTableDPS", 
    "as_setAddButtonStateS", 
    "as_setInitDataS", 
    "as_updateTableSortFieldS", 
    "setVehicleSelected"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.addButtonClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectPopoverMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.applyFilters

- Kind: method
- Signature: (self, nation, vehicleType, level, isMain, hangarOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nation", 
      "vehicleType", 
      "level", 
      "isMain", 
      "hangarOnly"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.as_getTableDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectPopoverMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.as_setAddButtonStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectPopoverMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectPopoverMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.as_updateTableSortFieldS

- Kind: method
- Signature: (self, sortField, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sortField", 
      "sortDirection"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectPopoverMeta.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.setVehicleSelected

- Kind: method
- Signature: (self, dbID, autoClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "autoClose"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesDataProvider__sortingMethod", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getLastSortMethod", 
    "getSelected", 
    "pySortOn", 
    "sortedCollection", 
    "toggleSelectionByID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider._VehiclesDataProvider__sortingMethod

- Kind: method
- Signature: (self, item, field)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "field"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.buildList

- Kind: method
- Signature: (self, vehicleVOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleVOs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.getLastSortMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.getSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.toggleSelectionByID

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/popover/vehicle_select_popover_base.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.sortByFields

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "fields", 
      "sequence", 
      "valueGetter"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:__builtin__.method_descriptor>"
    ], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase._initDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase._updateSortField (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase — INHERITS → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.addButtonClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.applyFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.as_getTableDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.as_setAddButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.as_updateTableSortFieldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider._VehiclesDataProvider__sortingMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.getLastSortMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.getSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.toggleSelectionByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehiclesDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:45Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 35 relationships.
