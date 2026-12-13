# helpers.rest_bonus runtime API

- Module: helpers.rest_bonus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:21Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### helpers.rest_bonus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "REST_BONUS_BASE_FACTOR", 
    "REST_BONUS_XP_FACTOR_BONUS", 
    "absolute_import", 
    "getRestBonusData", 
    "typing"
  ]
}

### helpers.rest_bonus.REST_BONUS_BASE_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.rest_bonus.REST_BONUS_XP_FACTOR_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.rest_bonus.getRestBonusData

- Kind: function
- Signature: (questsProgress, restBonusQuests)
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

- helpers.rest_bonus — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:21Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
