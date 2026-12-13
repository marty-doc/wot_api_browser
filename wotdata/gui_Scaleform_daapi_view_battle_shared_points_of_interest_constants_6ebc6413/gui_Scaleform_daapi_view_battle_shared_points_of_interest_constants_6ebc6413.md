# gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:27Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "POI_CONSTS", 
    "POI_STATUS_UI_MAPPING", 
    "POI_TYPE_UI_MAPPING", 
    "PoiStatus", 
    "PoiType", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.POI_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "POI_STATUS_ACTIVE", 
    "POI_STATUS_CAPTURING", 
    "POI_STATUS_COOLDOWN", 
    "POI_TYPE_ARTILLERY", 
    "POI_TYPE_ILLUMINATION_FLARE", 
    "POI_TYPE_RECON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ARTILLERY", 
    "ILLUMINATION_FLARE", 
    "RECON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.POI_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiType — INHERITS → enum.IntEnum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:27Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
