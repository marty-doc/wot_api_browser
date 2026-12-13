# gui.Scaleform.daapi.view.lobby.vehicle_selector_base runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_selector_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:29Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "REQ_CRITERIA", 
    "VEHICLE_SELECTOR_CONSTANTS", 
    "VehicleSelectorBase", 
    "absolute_import", 
    "lrange", 
    "packNationsFilter", 
    "packVehicleLevelsFilter", 
    "packVehicleTypesFilter", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VEHICLE_SELECTOR_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "VISIBLE_ALL", 
    "VISIBLE_COMPATIBLE_ONLY", 
    "VISIBLE_IS_MAIN", 
    "VISIBLE_LEVEL", 
    "VISIBLE_NATION", 
    "VISIBLE_NONE", 
    "VISIBLE_VEHICLE_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initFilter", 
    "_makeVehicleVOAction", 
    "_parseFilters", 
    "_updateData", 
    "_updateFilter", 
    "getFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._initFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._makeVehicleVOAction

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._parseFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._updateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._updateFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.packNationsFilter

- Kind: function
- Signature: (nations=(u'germany', u'ussr', u'usa', u'france', u'uk', u'china', u'japan', u'czech', u')
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.packVehicleLevelsFilter

- Kind: function
- Signature: (levelRange=(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11))
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.packVehicleTypesFilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_selector_base.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VEHICLE_SELECTOR_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._makeVehicleVOAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._parseFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase._updateFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase.getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:29Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 16 relationships.
