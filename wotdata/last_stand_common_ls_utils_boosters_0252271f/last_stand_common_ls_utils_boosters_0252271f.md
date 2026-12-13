# last_stand_common.ls_utils.boosters runtime API

- Module: last_stand_common.ls_utils.boosters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:47Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### last_stand_common.ls_utils.boosters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BOOSTER_FACTOR_OPERATIONS", 
    "absolute_import", 
    "applyBoosterFactors", 
    "getFactorsDiff", 
    "getVehicleBoosterFactorsComponent"
  ]
}

### last_stand_common.ls_utils.boosters.BOOSTER_FACTOR_OPERATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ADD", 
    "ADD_PERCENT", 
    "ALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.ls_utils.boosters.applyBoosterFactors

- Kind: function
- Signature: (value, factorName, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand_common.ls_utils.boosters.getFactorsDiff

- Kind: function
- Signature: (factors1, factors2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand_common.ls_utils.boosters.getVehicleBoosterFactorsComponent

- Kind: function
- Signature: (vehicle)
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

- last_stand_common.ls_utils.boosters.BOOSTER_FACTOR_OPERATIONS — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:47Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
