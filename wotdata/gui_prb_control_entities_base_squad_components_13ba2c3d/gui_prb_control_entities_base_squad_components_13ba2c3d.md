# gui.prb_control.entities.base.squad.components runtime API

- Module: gui.prb_control.entities.base.squad.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:47Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.squad.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "MAX_VEHICLE_LEVEL", 
    "SquadRestrictionsProvider", 
    "_countVehiclesByCompDescr", 
    "_countVehiclesByTagAndLevel", 
    "_getVehicleInfo", 
    "_totalVehNumberByLevels", 
    "absolute_import", 
    "account_helpers", 
    "defaultdict", 
    "getVehicleType", 
    "typing", 
    "viewitems", 
    "viewkeys"
  ]
}

### gui.prb_control.entities.base.squad.components.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SquadRestrictionsProvider__applyVehicleGroupsRestrictions", 
    "_SquadRestrictionsProvider__getTagsWithoutSlot", 
    "_SquadRestrictionsProvider__squadRestrictions", 
    "_getAllSelectedVehicles", 
    "_unitEntity", 
    "fini", 
    "hasSlotForVehicle", 
    "init", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions

- Kind: method
- Signature: (intCDs, platoonVehicleGroupsRestrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot

- Kind: method
- Signature: (vehicles, platoonTagRestrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._getAllSelectedVehicles

- Kind: method
- Signature: (self, ignoreOwnVehiclesInUnit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.hasSlotForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.init

- Kind: method
- Signature: (self, unitEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.components._countVehiclesByCompDescr

- Kind: function
- Signature: (intCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.squad.components._countVehiclesByTagAndLevel

- Kind: function
- Signature: (vehicles, tagsToCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.squad.components._getVehicleInfo

- Kind: function
- Signature: (vehicle, tagsToGet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.squad.components._totalVehNumberByLevels

- Kind: function
- Signature: (countedVehiclesByLevels, levels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.squad.components.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.prb_control.entities.base.squad.components.getVehicleType

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.squad.components.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.squad.components.viewkeys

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

- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.isValid (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.components.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.prb_control.entities.base.squad.components — IMPORTS → account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:47Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 12 relationships.
