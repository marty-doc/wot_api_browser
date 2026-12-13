# Static script analysis

- Source: scripts/client/gui/battle_control/controllers/battle_hints/component.py
- Source type: loose
- Package: 
- SHA-1: 6f927624ede3115360dba09a24d02472cf820e5c
- Status: **SOURCE_PARSED**
- Module: component

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 11)
- IBattleHintView — class (line 13)
  - Bases: object
- IBattleHintView.showHint — method (line 15)
  - Arguments: self; model; params
- IBattleHintView.hideHint — method (line 18)
  - Arguments: self; hint
  - Defaults: Name(id='None', ctx=Load())
- BattleHintComponent — class (line 22)
  - Bases: IBattleHintView
- BattleHintComponent.__sessionProvider — assignment (line 23)
- BattleHintComponent.__init__ — method (line 25)
  - Arguments: self; battleHintsQueueParams
  - Defaults: Name(id='None', ctx=Load())
- BattleHintComponent.getBattleHintsQueueParams — method (line 33)
  - Arguments: self
- BattleHintComponent.showHint — method (line 36)
  - Arguments: self; model; params
  - Defaults: Name(id='None', ctx=Load())
- BattleHintComponent.hideHint — method (line 39)
  - Arguments: self
- BattleHintComponent.cancelFadeOut — method (line 42)
  - Arguments: self
- BattleHintComponent.onFadeOutFinished — method (line 45)
  - Arguments: self
- BattleHintComponent.onFadeOutFinished.battleHints — assignment (line 46)
- BattleHintComponent._showHint — method (line 52)
  - Arguments: self; model; params
- BattleHintComponent._hideHint — method (line 55)
  - Arguments: self
- BattleHintComponent._cancelFadeOut — method (line 58)
  - Arguments: self

## Imports and inheritance

- component -> __future__ (IMPORTS, line 2)
- component -> typing (IMPORTS, line 3)
- component -> helpers (IMPORTS, line 4)
- component -> skeletons.gui.battle_session (IMPORTS, line 5)
- component -> gui.battle_control.controllers.battle_hints.common (IMPORTS, line 6)
- component -> gui.battle_control.controllers.battle_hints.queues (IMPORTS, line 7)
- component -> hints.battle.schemas.base (IMPORTS, line 9)
- component -> gui.battle_control.controllers.battle_hints.controller (IMPORTS, line 10)
- component.IBattleHintView -> object (INHERITS, line 13)
- component.BattleHintComponent -> IBattleHintView (INHERITS, line 22)

## Function and method calls

- component -> getLogger (line 11)
- BattleHintComponent -> dependency.descriptor (line 23)
- BattleHintComponent.__init__ -> BattleHintQueueParams (line 28)
- BattleHintComponent.__init__ -> format (line 28)
- BattleHintComponent.__init__ -> id (line 28)
- BattleHintComponent.__init__ -> super().__init__ (line 29)
- BattleHintComponent.__init__ -> super (line 29)
- BattleHintComponent.__init__ -> _logger.debug (line 30)
- BattleHintComponent.showHint -> self._showHint (line 37)
- BattleHintComponent.hideHint -> self._hideHint (line 40)
- BattleHintComponent.cancelFadeOut -> self._cancelFadeOut (line 43)
- BattleHintComponent.onFadeOutFinished -> _logger.warning (line 48)
- BattleHintComponent.onFadeOutFinished -> battleHints.onFadeOutFinished (line 50)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 8)
- dependency.descriptor [LOAD] (line 23)
- self.__battleHintsQueueParams [STORE] (line 26)
- self.__battleHintsQueueParams [LOAD] (line 27)
- self.__battleHintsQueueParams [STORE] (line 28)
- format [LOAD] (line 28)
- self.__class__.__name__ [LOAD] (line 28)
- self.__class__ [LOAD] (line 28)
- super().__init__ [LOAD] (line 29)
- _logger.debug [LOAD] (line 30)
- self.__battleHintsQueueParams [LOAD] (line 30)
- self.__battleHintsQueueParams [LOAD] (line 34)
- self._showHint [LOAD] (line 37)
- self._hideHint [LOAD] (line 40)
- self._cancelFadeOut [LOAD] (line 43)
- self.__sessionProvider.dynamic.battleHints [LOAD] (line 46)
- self.__sessionProvider.dynamic [LOAD] (line 46)
- self.__sessionProvider [LOAD] (line 46)
- _logger.warning [LOAD] (line 48)
- battleHints.onFadeOutFinished [LOAD] (line 50)

## Control flow and exception handling

- IF in component (line 8)
- ATTRIBUTE_ASSIGNMENT in BattleHintComponent.__init__ (line 26)
- IF in BattleHintComponent.__init__ (line 27)
- ATTRIBUTE_ASSIGNMENT in BattleHintComponent.__init__ (line 28)
- RETURN in BattleHintComponent.__init__ (line 31)
- RETURN in BattleHintComponent.getBattleHintsQueueParams (line 34)
- IF in BattleHintComponent.onFadeOutFinished (line 47)
- RETURN in BattleHintComponent.onFadeOutFinished (line 49)
- RAISE in BattleHintComponent._showHint (line 53)
- RAISE in BattleHintComponent._hideHint (line 56)

## Name references

- typing in component (line 8)
- getLogger in component (line 11)
- dependency in BattleHintComponent (line 23)
- IBattleSessionProvider in BattleHintComponent (line 23)
- self in BattleHintComponent.__init__ (line 26)
- battleHintsQueueParams in BattleHintComponent.__init__ (line 26)
- self in BattleHintComponent.__init__ (line 27)
- None in BattleHintComponent.__init__ (line 27)
- self in BattleHintComponent.__init__ (line 28)
- BattleHintQueueParams in BattleHintComponent.__init__ (line 28)
- self in BattleHintComponent.__init__ (line 28)
- id in BattleHintComponent.__init__ (line 28)
- self in BattleHintComponent.__init__ (line 28)
- super in BattleHintComponent.__init__ (line 29)
- BattleHintComponent in BattleHintComponent.__init__ (line 29)
- self in BattleHintComponent.__init__ (line 29)
- args in BattleHintComponent.__init__ (line 29)
- kwargs in BattleHintComponent.__init__ (line 29)
- _logger in BattleHintComponent.__init__ (line 30)
- self in BattleHintComponent.__init__ (line 30)
- self in BattleHintComponent.getBattleHintsQueueParams (line 34)
- self in BattleHintComponent.showHint (line 37)
- model in BattleHintComponent.showHint (line 37)
- params in BattleHintComponent.showHint (line 37)
- self in BattleHintComponent.hideHint (line 40)
- self in BattleHintComponent.cancelFadeOut (line 43)
- self in BattleHintComponent.onFadeOutFinished (line 46)
- battleHints in BattleHintComponent.onFadeOutFinished (line 47)
- _logger in BattleHintComponent.onFadeOutFinished (line 48)
- battleHints in BattleHintComponent.onFadeOutFinished (line 50)
- self in BattleHintComponent.onFadeOutFinished (line 50)
- NotImplementedError in BattleHintComponent._showHint (line 53)
- NotImplementedError in BattleHintComponent._hideHint (line 56)
