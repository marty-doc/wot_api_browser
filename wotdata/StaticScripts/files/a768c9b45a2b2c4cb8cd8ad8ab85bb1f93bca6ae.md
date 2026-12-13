# Static script analysis

- Source: scripts/client/gui/battle_control/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 110f9c1165299fe7851da0f2aed454e51ec7fe5d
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

- __all__ — assignment (line 6)
- getBattleSessionConfig — function (line 8)
  - Arguments: manager

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> gui.battle_control.battle_session (IMPORTS, line 3)
- __init__ -> gui.battle_control.controllers (IMPORTS, line 4)
- __init__ -> skeletons.gui.battle_session (IMPORTS, line 5)

## Function and method calls

- getBattleSessionConfig -> manager.addInstance (line 9)
- getBattleSessionConfig -> BattleSessionProvider (line 9)

## Attribute access

- manager.addInstance [LOAD] (line 9)

## Control flow and exception handling


## Name references

- manager in getBattleSessionConfig (line 9)
- IBattleSessionProvider in getBattleSessionConfig (line 9)
- BattleSessionProvider in getBattleSessionConfig (line 9)
