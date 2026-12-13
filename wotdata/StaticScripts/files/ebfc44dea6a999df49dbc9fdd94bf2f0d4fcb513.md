# Static script analysis

- Source: scripts/client/last_stand/gui/battle_control/ls_battle_constants.pyc
- Source type: loose
- Package: 
- SHA-1: 42946306682e59c047b757ab0bf5a4e1124919a6
- Status: **BYTECODE_DECOMPILED**
- Module: ls_battle_constants

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VEHICLE_VIEW_STATE — class (line 6)
  - Bases: battle_constants.VEHICLE_VIEW_STATE; ConstInjector
- VEHICLE_VIEW_STATE.LS_MAX_HEALTH — assignment (line 7)
- VEHICLE_VIEW_STATE.LS_BUFF — assignment (line 8)

## Imports and inheritance

- ls_battle_constants -> __future__ (IMPORTS, line 2)
- ls_battle_constants -> gui.battle_control (IMPORTS, line 3)
- ls_battle_constants -> constants_utils (IMPORTS, line 4)
- ls_battle_constants.VEHICLE_VIEW_STATE -> battle_constants.VEHICLE_VIEW_STATE (INHERITS, line 6)
- ls_battle_constants.VEHICLE_VIEW_STATE -> ConstInjector (INHERITS, line 6)

## Function and method calls


## Attribute access


## Control flow and exception handling


## Name references

