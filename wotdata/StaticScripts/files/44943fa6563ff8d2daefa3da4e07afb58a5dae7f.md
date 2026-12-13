# Static script analysis

- Source: scripts/client/skeletons/gui/prebattle_hints/controller.py
- Source type: loose
- Package: 
- SHA-1: ea13540269cefb91487233cb10299bcd0e2bb08c
- Status: **SOURCE_PARSED**
- Module: controller

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- IPrebattleHintsController — class (line 7)
  - Bases: object
- IPrebattleHintsController.fini — method (line 9)
  - Arguments: self
- IPrebattleHintsController.isEnabled — method (line 12)
  - Arguments: self
- IPrebattleHintsController.isEnabledForCurrentBattleSession — method (line 15)
  - Arguments: self
- IPrebattleHintsController.addControlStrategy — method (line 18)
  - Arguments: self; arenaBonusType; strategy
- IPrebattleHintsController.removeControlStrategy — method (line 21)
  - Arguments: self; arenaBonusType
- IPrebattleHintsController.onShowHintsWindowSuccess — method (line 24)
  - Arguments: self; hint
- IPrebattleHintsControlStrategy — class (line 28)
  - Bases: object
- IPrebattleHintsControlStrategy.hasHintToShow — method (line 30)
  - Arguments: self; arenaBonusType
- IPrebattleHintsControlStrategy.getHintToShow — method (line 33)
  - Arguments: self; arenaBonusType
- IPrebattleHintsControlStrategy.onShowHintsWindowSuccess — method (line 36)
  - Arguments: self; hint

## Imports and inheritance

- controller -> __future__ (IMPORTS, line 2)
- controller -> typing (IMPORTS, line 3)
- controller -> hints_common.prebattle.schemas (IMPORTS, line 5)
- controller.IPrebattleHintsController -> object (INHERITS, line 7)
- controller.IPrebattleHintsControlStrategy -> object (INHERITS, line 28)

## Function and method calls


## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 4)

## Control flow and exception handling

- IF in controller (line 4)
- RAISE in IPrebattleHintsController.fini (line 10)
- RAISE in IPrebattleHintsController.isEnabled (line 13)
- RAISE in IPrebattleHintsController.isEnabledForCurrentBattleSession (line 16)
- RAISE in IPrebattleHintsController.addControlStrategy (line 19)
- RAISE in IPrebattleHintsController.removeControlStrategy (line 22)
- RAISE in IPrebattleHintsController.onShowHintsWindowSuccess (line 25)
- RAISE in IPrebattleHintsControlStrategy.hasHintToShow (line 31)
- RAISE in IPrebattleHintsControlStrategy.getHintToShow (line 34)
- RAISE in IPrebattleHintsControlStrategy.onShowHintsWindowSuccess (line 37)

## Name references

- typing in controller (line 4)
- NotImplementedError in IPrebattleHintsController.fini (line 10)
- NotImplementedError in IPrebattleHintsController.isEnabled (line 13)
- NotImplementedError in IPrebattleHintsController.isEnabledForCurrentBattleSession (line 16)
- NotImplementedError in IPrebattleHintsController.addControlStrategy (line 19)
- NotImplementedError in IPrebattleHintsController.removeControlStrategy (line 22)
- NotImplementedError in IPrebattleHintsController.onShowHintsWindowSuccess (line 25)
- NotImplementedError in IPrebattleHintsControlStrategy.hasHintToShow (line 31)
- NotImplementedError in IPrebattleHintsControlStrategy.getHintToShow (line 34)
- NotImplementedError in IPrebattleHintsControlStrategy.onShowHintsWindowSuccess (line 37)
