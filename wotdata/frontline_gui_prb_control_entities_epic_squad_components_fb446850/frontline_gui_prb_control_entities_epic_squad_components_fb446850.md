# frontline.gui.prb_control.entities.epic.squad.components runtime API

- Module: frontline.gui.prb_control.entities.epic.squad.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:36Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.entities.epic.squad.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EpicSquadRestrictionsProvider", 
    "SquadRestrictionsProvider", 
    "absolute_import", 
    "account_helpers", 
    "getVehicleType", 
    "typing"
  ]
}

### frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAllSelectedVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
  ]
}

### frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider._getAllSelectedVehicles

- Kind: method
- Signature: (self, ignoreOwnVehiclesInUnit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider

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

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions

- Kind: method
- Signature: (intCDs, platoonVehicleGroupsRestrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot

- Kind: method
- Signature: (vehicles, platoonTagRestrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._getAllSelectedVehicles

- Kind: method
- Signature: (self, ignoreOwnVehiclesInUnit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.hasSlotForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.init

- Kind: method
- Signature: (self, unitEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

### frontline.gui.prb_control.entities.epic.squad.components.getVehicleType

- Kind: function
- Signature: (compactDescr)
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

- frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider — INHERITS → gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.hasSlotForVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.isValid (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.components — IMPORTS → account_helpers (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.squad.components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:51Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
