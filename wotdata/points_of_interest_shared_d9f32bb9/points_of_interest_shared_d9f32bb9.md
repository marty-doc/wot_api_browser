# points_of_interest_shared runtime API

- Module: points_of_interest_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:21Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### points_of_interest_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ENEMY_VEHICLE_ID", 
    "INT_2_POI_STATUS", 
    "INVALID_TIMESTAMP", 
    "POI_EQUIPMENT_TAG", 
    "PoiBlockReasons", 
    "PoiEquipmentNamesByPoiType", 
    "PoiStatus", 
    "PoiType", 
    "PoiTypesByPoiEquipmentName", 
    "absolute_import", 
    "enum"
  ]
}

### points_of_interest_shared.ENEMY_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### points_of_interest_shared.INVALID_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### points_of_interest_shared.POI_EQUIPMENT_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### points_of_interest_shared.PoiBlockReasons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "DAMAGE", 
    "EQUIPMENT", 
    "OVERTURNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest_shared.PoiStatus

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

### points_of_interest_shared.PoiType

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

- points_of_interest_shared.PoiBlockReasons — INHERITS → enum.IntEnum (Runtime class __bases__)
- points_of_interest_shared.PoiStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- points_of_interest_shared.PoiType — INHERITS → enum.IntEnum (Runtime class __bases__)
- points_of_interest_shared — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:21Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 4 relationships.
