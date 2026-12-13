# ArtilleryEquipment runtime API

- Module: ArtilleryEquipment
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:31Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### ArtilleryEquipment

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ArtilleryEquipment", 
    "BigWorld", 
    "absolute_import", 
    "math_utils"
  ]
}

### ArtilleryEquipment.ArtilleryEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "launchVelocity"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### ArtilleryEquipment.ArtilleryEquipment.launchVelocity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArtilleryEquipment.ArtilleryEquipment"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArtilleryEquipment.ArtilleryEquipment — DECLARES_PROPERTY → ArtilleryEquipment.ArtilleryEquipment.launchVelocity (Runtime property descriptor)
- ArtilleryEquipment.ArtilleryEquipment — INHERITS → BigWorld.UserDataObject (Runtime class __bases__)
- ArtilleryEquipment — IMPORTS → BigWorld (Runtime module namespace reference)
- ArtilleryEquipment — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:31Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
