# gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:47Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FortVehicleSelectPopoverMeta", 
    "VehicleSelectPopoverBase"
  ]
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onFilterChange", 
    "onFrozenChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase"
  ]
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta.onFilterChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta.onFrozenChange

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._initDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._updateSortField

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase.setVehicleSelected

- Kind: method
- Signature: (self, dbID, autoClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta.onFrozenChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._initDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._updateSortField (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase — INHERITS → gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:47Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
