# crystal_rewards_common runtime API

- Module: crystal_rewards_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:07Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### crystal_rewards_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "SoftException", 
    "absolute_import", 
    "readCrystalRewards"
  ]
}

### crystal_rewards_common.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### crystal_rewards_common.readCrystalRewards

- Kind: function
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

- crystal_rewards_common.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:07Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
