# gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:27Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "PoiEquipmentNamesByPoiType", 
    "PoiTypesByPoiEquipmentName", 
    "absolute_import", 
    "division", 
    "getPoiCooldownProgress", 
    "getPoiEquipmentByType", 
    "getPoiTypeByEquipment", 
    "typing", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers.getPoiCooldownProgress

- Kind: function
- Signature: (poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers.getPoiEquipmentByType

- Kind: function
- Signature: (poiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers.getPoiTypeByEquipment

- Kind: function
- Signature: (equipment)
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

- gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:27Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
