# rent_common runtime API

- Module: rent_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:45Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### rent_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CREDITS_TO_GOLD_CONVERSION_RATE", 
    "GOLD_TO_CREDITS_CONVERSION_RATE", 
    "RENT_TYPE_TO_DURATION", 
    "SeasonRentDuration", 
    "calculateSeasonRentPrice", 
    "division", 
    "isWithinMaxRentTime", 
    "makeRentID", 
    "parseRentID"
  ]
}

### rent_common.CREDITS_TO_GOLD_CONVERSION_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### rent_common.GOLD_TO_CREDITS_CONVERSION_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### rent_common.SeasonRentDuration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ENTIRE_SEASON", 
    "SEASON_CYCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### rent_common.calculateSeasonRentPrice

- Kind: function
- Signature: (priceForLastCycle, priceForSeason, currentCycleIdx, numCycles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "priceForLastCycle", 
      "priceForSeason", 
      "currentCycleIdx", 
      "numCycles"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/rent_common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### rent_common.isWithinMaxRentTime

- Kind: function
- Signature: (maxRentDuration, rentLeftTime, daysToRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "maxRentDuration", 
      "rentLeftTime", 
      "daysToRent"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/rent_common.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### rent_common.makeRentID

- Kind: function
- Signature: (rentType, packageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rentType", 
      "packageID"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/rent_common.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### rent_common.parseRentID

- Kind: function
- Signature: (rentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rentID"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/rent_common.py", 
    "first_line": 42, 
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

- rent_common.SeasonRentDuration — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:45Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 1 relationships.
