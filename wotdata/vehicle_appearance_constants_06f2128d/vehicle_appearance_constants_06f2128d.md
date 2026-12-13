# vehicle_appearance.constants runtime API

- Module: vehicle_appearance.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:20Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### vehicle_appearance.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AppearanceState", 
    "DEFAULT_STICKERS_ALPHA", 
    "DIRT_UPDATE_MIN_TIME", 
    "PERIODIC_UPDATE_TIME", 
    "absolute_import", 
    "enum"
  ]
}

### vehicle_appearance.constants.AppearanceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVATED", 
    "COMPONENTS_CREATED", 
    "CONSTRUCTED", 
    "CREATED", 
    "DEACTIVATED", 
    "DESTROYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### vehicle_appearance.constants.DEFAULT_STICKERS_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_appearance.constants.DIRT_UPDATE_MIN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_appearance.constants.PERIODIC_UPDATE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_appearance.constants.AppearanceState — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicle_appearance.constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:20Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 2 relationships.
