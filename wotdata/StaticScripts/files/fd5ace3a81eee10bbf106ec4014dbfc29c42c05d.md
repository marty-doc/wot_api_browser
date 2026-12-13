# Static script analysis

- Source: scripts/client/frontline/gui/gui_constants.pyc
- Source type: loose
- Package: 
- SHA-1: d6c75d03c7d0611de13bbeb75a60c082427e9fa9
- Status: **BYTECODE_DECOMPILED**
- Module: gui_constants

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- QuestFlagTypes — class (line 7)
  - Bases: flag_constants.QuestFlagTypes; ConstInjector
- QuestFlagTypes._const_type — assignment (line 8)
- QuestFlagTypes.EPIC — assignment (line 9)
- ViewAlias — class (line 12)
  - Bases: VIEW_ALIAS; ConstInjector
- ViewAlias._const_type — assignment (line 13)

## Imports and inheritance

- gui_constants -> __future__ (IMPORTS, line 2)
- gui_constants -> constants_utils (IMPORTS, line 3)
- gui_constants -> gui.Scaleform.daapi.settings.views (IMPORTS, line 4)
- gui_constants -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers (IMPORTS, line 5)
- gui_constants.QuestFlagTypes -> flag_constants.QuestFlagTypes (INHERITS, line 7)
- gui_constants.QuestFlagTypes -> ConstInjector (INHERITS, line 7)
- gui_constants.ViewAlias -> VIEW_ALIAS (INHERITS, line 12)
- gui_constants.ViewAlias -> ConstInjector (INHERITS, line 12)

## Function and method calls


## Attribute access


## Control flow and exception handling


## Name references

- str in QuestFlagTypes (line 8)
- str in ViewAlias (line 13)
