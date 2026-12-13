# gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:01Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "RestoreVehiclesTabViewMeta", 
    "VehicleView"
  ]
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "restoreItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView"
  ]
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta.restoreItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_buildItems", 
    "_dispose", 
    "_getItemTypeID", 
    "_getVO", 
    "_onCacheResync", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._buildItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._onCacheResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta.restoreItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:01Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
