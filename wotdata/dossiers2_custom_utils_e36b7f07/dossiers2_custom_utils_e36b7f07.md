# dossiers2.custom.utils runtime API

- Module: dossiers2.custom.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:16Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### dossiers2.custom.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "absolute_import", 
    "arena_achievements", 
    "getInBattleSeriesIndex", 
    "getVehicleNationID", 
    "isVehicleSPG", 
    "vehicles"
  ]
}

### dossiers2.custom.utils.getInBattleSeriesIndex

- Kind: function
- Signature: (seriesName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.utils.getVehicleNationID

- Kind: function
- Signature: (vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.utils.isVehicleSPG

- Kind: function
- Signature: (vehTypeCompDescr)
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

- dossiers2.custom.utils — IMPORTS → arena_achievements (Runtime module namespace reference)
- dossiers2.custom.utils — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:16Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
