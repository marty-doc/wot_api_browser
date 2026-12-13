# gui.prb_control.entities.base.squad.mixins runtime API

- Module: gui.prb_control.entities.base.squad.mixins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:47Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.squad.mixins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "SquadRestrictionsMixin", 
    "SquadRestrictionsProvider"
  ]
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_createSquadRestrictionsProvider", 
    "finiRestrictedRoleDataProvider", 
    "hasSlotForVehicle", 
    "initRestrictedRoleDataProvider", 
    "isSquadRestrictionValid", 
    "isVehicleSuitableForSquad", 
    "squadRestrictions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.hasSlotForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.isSquadRestrictionValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider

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

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions

- Kind: method
- Signature: (intCDs, platoonVehicleGroupsRestrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot

- Kind: method
- Signature: (vehicles, platoonTagRestrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._getAllSelectedVehicles

- Kind: method
- Signature: (self, ignoreOwnVehiclesInUnit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.hasSlotForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.init

- Kind: method
- Signature: (self, unitEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — DECLARES_METHOD → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.isValid (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:47Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
