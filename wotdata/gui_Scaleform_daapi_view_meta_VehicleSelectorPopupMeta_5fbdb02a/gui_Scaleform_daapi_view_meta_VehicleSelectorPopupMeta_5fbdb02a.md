# gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:46Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "VehicleSelectorPopupMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setFiltersDataS", 
    "as_setListDataS", 
    "as_setListModeS", 
    "as_setListRendererS", 
    "as_setTextsS", 
    "onFiltersUpdate", 
    "onSelectVehicles"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setFiltersDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListDataS

- Kind: method
- Signature: (self, listData, selectedItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "listData", 
      "selectedItems"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListModeS

- Kind: method
- Signature: (self, isMultipleSelect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMultipleSelect"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListRendererS

- Kind: method
- Signature: (self, listRenderer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listRenderer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setTextsS

- Kind: method
- Signature: (self, titleText, infoText, selectButtonLabel, cancelButtonLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "titleText", 
      "infoText", 
      "selectButtonLabel", 
      "cancelButtonLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onFiltersUpdate

- Kind: method
- Signature: (self, nation, vehicleType, isMain, level, compatibleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nation", 
      "vehicleType", 
      "isMain", 
      "level", 
      "compatibleOnly"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onSelectVehicles

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.py", 
    "first_line": 15, 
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

- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setFiltersDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListRendererS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setTextsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onFiltersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onSelectVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:46Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
