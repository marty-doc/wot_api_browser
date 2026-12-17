# ItemRestore runtime API

- Module: ItemRestore
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:40Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### ItemRestore

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 2, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "defaultBuyPrice", 
      "exchangeRate", 
      "sellPriceFactor", 
      "sellToRestoreFactor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/ItemRestore.py", 
    "first_line": 28, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:40Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
