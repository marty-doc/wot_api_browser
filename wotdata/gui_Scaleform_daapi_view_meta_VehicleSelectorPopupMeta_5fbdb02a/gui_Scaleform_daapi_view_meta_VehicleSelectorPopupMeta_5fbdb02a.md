# gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:11Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 5, 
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
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListDataS

- Kind: method
- Signature: (self, listData, selectedItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListModeS

- Kind: method
- Signature: (self, isMultipleSelect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListRendererS

- Kind: method
- Signature: (self, listRenderer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setTextsS

- Kind: method
- Signature: (self, titleText, infoText, selectButtonLabel, cancelButtonLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onFiltersUpdate

- Kind: method
- Signature: (self, nation, vehicleType, isMain, level, compatibleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onSelectVehicles

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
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

- 2026-12-13T12:29:11Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
