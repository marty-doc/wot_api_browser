# Static script analysis

- Source: scripts/common/ItemRestore.pyc
- Source type: loose
- Package: 
- SHA-1: 1fb118aeccacfc6badf91569a33308a4814d727c
- Status: **BYTECODE_DECOMPILED**
- Module: ItemRestore

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RESTORE_VEHICLE_TYPE — class (line 4)
- RESTORE_VEHICLE_TYPE.PREMIUM — assignment (line 5)
- RESTORE_VEHICLE_TYPE.ACTION — assignment (line 6)
- getVehicleRestorePrice — function (line 9)
  - Arguments: defaultBuyPrice; exchangeRate; sellPriceFactor; sellToRestoreFactor
- getVehicleRestorePrice.credits — assignment (line 10)

## Imports and inheritance


## Function and method calls

- getVehicleRestorePrice -> int (line 11)

## Attribute access


## Control flow and exception handling

- RETURN in getVehicleRestorePrice (line 11)

## Name references

- defaultBuyPrice in getVehicleRestorePrice (line 10)
- defaultBuyPrice in getVehicleRestorePrice (line 10)
- exchangeRate in getVehicleRestorePrice (line 10)
- int in getVehicleRestorePrice (line 11)
- credits in getVehicleRestorePrice (line 11)
- sellPriceFactor in getVehicleRestorePrice (line 11)
- sellToRestoreFactor in getVehicleRestorePrice (line 11)
