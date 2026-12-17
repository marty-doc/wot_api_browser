# last_stand_common.ls_utils.boosters runtime API

- Module: last_stand_common.ls_utils.boosters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:27Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### last_stand_common.ls_utils.boosters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 3, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "factorName", 
      "factors"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/boosters.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.ls_utils.boosters.getFactorsDiff

- Kind: function
- Signature: (factors1, factors2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "factors1", 
      "factors2"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/boosters.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.ls_utils.boosters.getVehicleBoosterFactorsComponent

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/boosters.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand_common.ls_utils.boosters.BOOSTER_FACTOR_OPERATIONS — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:27Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
