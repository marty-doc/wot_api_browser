# Static script analysis

- Source: scripts/client/gui/prebattle_hints/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 4041197f6845639896291b60f67725b40c12c6e5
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

- controllersConfig — function (line 7)
  - Arguments: manager

## Imports and inheritance

- __init__ -> gui.prebattle_hints.controller (IMPORTS, line 2)
- __init__ -> gui.prebattle_hints.newbie_controller (IMPORTS, line 3)
- __init__ -> skeletons.gui.prebattle_hints.controller (IMPORTS, line 4)
- __init__ -> skeletons.gui.prebattle_hints.newbie_controller (IMPORTS, line 5)

## Function and method calls

- controllersConfig -> manager.addInstance (line 8)
- controllersConfig -> PrebattleHintsController (line 8)
- controllersConfig -> manager.addInstance (line 9)
- controllersConfig -> NewbiePrebattleHintsController (line 9)

## Attribute access

- manager.addInstance [LOAD] (line 8)
- manager.addInstance [LOAD] (line 9)

## Control flow and exception handling


## Name references

- manager in controllersConfig (line 8)
- IPrebattleHintsController in controllersConfig (line 8)
- PrebattleHintsController in controllersConfig (line 8)
- manager in controllersConfig (line 9)
- INewbiePrebattleHintsController in controllersConfig (line 9)
- NewbiePrebattleHintsController in controllersConfig (line 9)
