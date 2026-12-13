# battle_results.random runtime API

- Module: battle_results.random
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:49Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### battle_results.random

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "Rating", 
    "absolute_import"
  ]
}

### battle_results.random.ENTRY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

### battle_results.random.Rating

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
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

- battle_results.random.Rating — INHERITS → enum.IntEnum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:49Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
