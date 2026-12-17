# gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:47Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SmartPopOverView", 
    "VehicleSelectPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.SmartPopOverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta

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

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.addButtonClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta", 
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

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.applyFilters

- Kind: method
- Signature: (self, nation, vehicleType, level, isMain, hangarOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta", 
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

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_getTableDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta", 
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

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setAddButtonStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta", 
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

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta", 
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

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_updateTableSortFieldS

- Kind: method
- Signature: (self, sortField, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta", 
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

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.setVehicleSelected

- Kind: method
- Signature: (self, dbID, autoClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.addButtonClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.applyFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_getTableDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setAddButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_updateTableSortFieldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:47Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
