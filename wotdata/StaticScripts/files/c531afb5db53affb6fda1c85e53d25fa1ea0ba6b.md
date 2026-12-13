# Static script analysis

- Source: scripts/client/BattleHintsComponent.pyc
- Source type: loose
- Package: 
- SHA-1: bd9b20dd8f9448a23320719e771b1feec1abddee
- Status: **BYTECODE_DECOMPILED**
- Module: BattleHintsComponent

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 8)
- BattleHintsComponent — class (line 12)
  - Bases: DynamicScriptComponent
- BattleHintsComponent.sessionProvider — assignment (line 13)
- BattleHintsComponent.showHint — method (line 15)
  - Arguments: self; hintName; hintParams; immediately
  - Defaults: Name(id='False', ctx=Load())
- BattleHintsComponent.showHint.controller — assignment (line 16)
- BattleHintsComponent.hideHint — method (line 22)
  - Arguments: self; hintName
- BattleHintsComponent.hideHint.controller — assignment (line 23)
- BattleHintsComponent.removeHint — method (line 29)
  - Arguments: self; hintName; hide
  - Defaults: Name(id='False', ctx=Load())
- BattleHintsComponent.removeHint.controller — assignment (line 30)

## Imports and inheritance

- BattleHintsComponent -> __future__ (IMPORTS, line 2)
- BattleHintsComponent -> typing (IMPORTS, line 3)
- BattleHintsComponent -> logging (IMPORTS, line 4)
- BattleHintsComponent -> BigWorld (IMPORTS, line 5)
- BattleHintsComponent -> helpers (IMPORTS, line 6)
- BattleHintsComponent -> skeletons.gui.battle_session (IMPORTS, line 7)
- BattleHintsComponent -> gui.battle_control.controllers.battle_hints.controller (IMPORTS, line 10)
- BattleHintsComponent.BattleHintsComponent -> DynamicScriptComponent (INHERITS, line 12)

## Function and method calls

- BattleHintsComponent -> logging.getLogger (line 8)
- BattleHintsComponent -> dependency.descriptor (line 13)
- BattleHintsComponent.showHint -> controller.showHint (line 18)
- BattleHintsComponent.showHint -> dict (line 18)
- BattleHintsComponent.showHint -> _logger.warning (line 20)
- BattleHintsComponent.hideHint -> controller.hideHint (line 25)
- BattleHintsComponent.hideHint -> _logger.warning (line 27)
- BattleHintsComponent.removeHint -> controller.removeHint (line 32)
- BattleHintsComponent.removeHint -> _logger.warning (line 34)

## Attribute access

- logging.getLogger [LOAD] (line 8)
- typing.TYPE_CHECKING [LOAD] (line 9)
- dependency.descriptor [LOAD] (line 13)
- self.sessionProvider.dynamic.battleHints [LOAD] (line 16)
- self.sessionProvider.dynamic [LOAD] (line 16)
- self.sessionProvider [LOAD] (line 16)
- controller.showHint [LOAD] (line 18)
- _logger.warning [LOAD] (line 20)
- self.sessionProvider.dynamic.battleHints [LOAD] (line 23)
- self.sessionProvider.dynamic [LOAD] (line 23)
- self.sessionProvider [LOAD] (line 23)
- controller.hideHint [LOAD] (line 25)
- _logger.warning [LOAD] (line 27)
- self.sessionProvider.dynamic.battleHints [LOAD] (line 30)
- self.sessionProvider.dynamic [LOAD] (line 30)
- self.sessionProvider [LOAD] (line 30)
- controller.removeHint [LOAD] (line 32)
- _logger.warning [LOAD] (line 34)

## Control flow and exception handling

- IF in BattleHintsComponent (line 9)
- IF in BattleHintsComponent.showHint (line 17)
- IF in BattleHintsComponent.hideHint (line 24)
- IF in BattleHintsComponent.removeHint (line 31)

## Name references

- logging in BattleHintsComponent (line 8)
- __name__ in BattleHintsComponent (line 8)
- typing in BattleHintsComponent (line 9)
- dependency in BattleHintsComponent (line 13)
- IBattleSessionProvider in BattleHintsComponent (line 13)
- self in BattleHintsComponent.showHint (line 16)
- controller in BattleHintsComponent.showHint (line 17)
- controller in BattleHintsComponent.showHint (line 18)
- hintName in BattleHintsComponent.showHint (line 18)
- dict in BattleHintsComponent.showHint (line 18)
- hintParams in BattleHintsComponent.showHint (line 18)
- immediately in BattleHintsComponent.showHint (line 18)
- _logger in BattleHintsComponent.showHint (line 20)
- self in BattleHintsComponent.hideHint (line 23)
- controller in BattleHintsComponent.hideHint (line 24)
- controller in BattleHintsComponent.hideHint (line 25)
- hintName in BattleHintsComponent.hideHint (line 25)
- _logger in BattleHintsComponent.hideHint (line 27)
- self in BattleHintsComponent.removeHint (line 30)
- controller in BattleHintsComponent.removeHint (line 31)
- controller in BattleHintsComponent.removeHint (line 32)
- hintName in BattleHintsComponent.removeHint (line 32)
- hide in BattleHintsComponent.removeHint (line 32)
- _logger in BattleHintsComponent.removeHint (line 34)
