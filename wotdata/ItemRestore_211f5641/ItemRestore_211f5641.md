# ItemRestore runtime API

- Module: ItemRestore
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:38Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### ItemRestore

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "RESTORE_VEHICLE_TYPE", 
    "getVehicleRestorePrice"
  ]
}

### ItemRestore.RESTORE_VEHICLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTION", 
    "PREMIUM"
  ], 
  "bases": []
}

### ItemRestore.getVehicleRestorePrice

- Kind: function
- Signature: (defaultBuyPrice, exchangeRate, sellPriceFactor, sellToRestoreFactor)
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:38Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
