# gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:05Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "SmartPopOverView", 
    "StorageVehicleSelectPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.SmartPopOverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "applyFilters", 
    "as_getTableDPS", 
    "as_setInitDataS", 
    "as_showDummyS", 
    "as_updateSearchS", 
    "as_updateTableSortFieldS", 
    "changeSearchNameVehicle", 
    "setVehicleSelected"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.applyFilters

- Kind: method
- Signature: (self, nation, vehicleType, level, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_getTableDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_showDummyS

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_updateSearchS

- Kind: method
- Signature: (self, searchInputLabel, searchInputName, searchInputTooltip, searchInputMaxChars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_updateTableSortFieldS

- Kind: method
- Signature: (self, sortField, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.changeSearchNameVehicle

- Kind: method
- Signature: (self, inputText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.setVehicleSelected

- Kind: method
- Signature: (self, intCD, autoClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.applyFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_getTableDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_showDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_updateSearchS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_updateTableSortFieldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:05Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
