# Static script analysis

- Source: scripts/client/last_stand/gui/prb_control/entities/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 10e534426eb7688e83f929a9221b9d2b5c494133
- Status: **BYTECODE_DECOMPILED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- vehicleAbilitiesCheck — function (line 6)
  - Arguments: func
- vehicleAbilitiesCheck.wrapper — function (line 9)
  - Decorators: Name(id='adisp_process', ctx=Load())
- vehicleAbilitiesCheck.wrapper.res — assignment (line 11)
- checkVehicleAbilitiesFull — function (line 21)
  - Arguments: vehicle; callback
  - Defaults: Name(id='None', ctx=Load())
  - Decorators: Name(id='adisp_process', ctx=Load())
- checkVehicleAbilitiesFull.result — assignment (line 23)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> adisp (IMPORTS, line 3)
- __init__ -> last_stand.gui.shared (IMPORTS, line 4)
- __init__ -> CurrentVehicle (IMPORTS, line 7)

## Function and method calls

- vehicleAbilitiesCheck.wrapper -> utils.checkAbilities (line 11)
- vehicleAbilitiesCheck.wrapper -> func (line 13)
- vehicleAbilitiesCheck.wrapper -> kwargs.get (line 14)
- vehicleAbilitiesCheck.wrapper -> kwargs.get() (line 15)
- vehicleAbilitiesCheck.wrapper -> kwargs.get (line 15)
- checkVehicleAbilitiesFull -> utils.checkAbilities (line 23)
- checkVehicleAbilitiesFull -> callback (line 24)

## Attribute access

- utils.checkAbilities [LOAD] (line 11)
- g_currentVehicle.item [LOAD] (line 11)
- kwargs.get [LOAD] (line 14)
- kwargs.get [LOAD] (line 15)
- utils.checkAbilities [LOAD] (line 23)

## Control flow and exception handling

- YIELD in vehicleAbilitiesCheck.wrapper (line 11)
- IF in vehicleAbilitiesCheck.wrapper (line 12)
- IF in vehicleAbilitiesCheck.wrapper (line 14)
- RETURN in vehicleAbilitiesCheck.wrapper (line 16)
- RETURN in vehicleAbilitiesCheck (line 18)
- YIELD in checkVehicleAbilitiesFull (line 23)

## Name references

- utils in vehicleAbilitiesCheck.wrapper (line 11)
- g_currentVehicle in vehicleAbilitiesCheck.wrapper (line 11)
- res in vehicleAbilitiesCheck.wrapper (line 12)
- func in vehicleAbilitiesCheck.wrapper (line 13)
- args in vehicleAbilitiesCheck.wrapper (line 13)
- kwargs in vehicleAbilitiesCheck.wrapper (line 13)
- kwargs in vehicleAbilitiesCheck.wrapper (line 14)
- None in vehicleAbilitiesCheck.wrapper (line 14)
- kwargs in vehicleAbilitiesCheck.wrapper (line 15)
- False in vehicleAbilitiesCheck.wrapper (line 15)
- wrapper in vehicleAbilitiesCheck (line 18)
- utils in checkVehicleAbilitiesFull (line 23)
- vehicle in checkVehicleAbilitiesFull (line 23)
- callback in checkVehicleAbilitiesFull (line 24)
- result in checkVehicleAbilitiesFull (line 24)
