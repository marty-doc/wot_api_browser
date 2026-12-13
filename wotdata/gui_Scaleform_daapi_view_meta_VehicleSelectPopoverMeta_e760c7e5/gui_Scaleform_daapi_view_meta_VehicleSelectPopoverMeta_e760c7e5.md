# gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:11Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 2, 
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
  "attribute_count": 9, 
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
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.applyFilters

- Kind: method
- Signature: (self, nation, vehicleType, level, isMain, hangarOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_getTableDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setAddButtonStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_updateTableSortFieldS

- Kind: method
- Signature: (self, sortField, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.setVehicleSelected

- Kind: method
- Signature: (self, dbID, autoClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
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

- 2026-12-13T12:29:11Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
