# rent_common runtime API

- Module: rent_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:34Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### rent_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 6, 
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
  "callable": true
}

### rent_common.isWithinMaxRentTime

- Kind: function
- Signature: (maxRentDuration, rentLeftTime, daysToRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### rent_common.makeRentID

- Kind: function
- Signature: (rentType, packageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### rent_common.parseRentID

- Kind: function
- Signature: (rentID)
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

- rent_common.SeasonRentDuration — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:34Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 1 relationships.
