# Static script analysis

- Source: scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_quests_model.py
- Source type: loose
- Package: 
- SHA-1: f22795962dc79e7197f6151a551cd43a09a09e84
- Status: **SOURCE_PARSED**
- Module: battle_quests_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleQuestsModel — class (line 5)
  - Bases: ViewModel
- BattleQuestsModel.__slots__ — assignment (line 6)
- BattleQuestsModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- BattleQuestsModel.getTasksBattle — method (line 11)
  - Arguments: self
- BattleQuestsModel.setTasksBattle — method (line 14)
  - Arguments: self; value
- BattleQuestsModel.getTasksBattleType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- BattleQuestsModel.getCurrentTimerDate — method (line 21)
  - Arguments: self
- BattleQuestsModel.setCurrentTimerDate — method (line 24)
  - Arguments: self; value
- BattleQuestsModel.getMissionsCompletedVisited — method (line 27)
  - Arguments: self
- BattleQuestsModel.setMissionsCompletedVisited — method (line 30)
  - Arguments: self; value
- BattleQuestsModel._initialize — method (line 33)
  - Arguments: self

## Imports and inheritance

- battle_quests_model -> frameworks.wulf (IMPORTS, line 2)
- battle_quests_model -> gui.impl.gen.view_models.common.missions.quest_model (IMPORTS, line 3)
- battle_quests_model.BattleQuestsModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- BattleQuestsModel.__init__ -> super().__init__ (line 9)
- BattleQuestsModel.__init__ -> super (line 9)
- BattleQuestsModel.getTasksBattle -> self._getArray (line 12)
- BattleQuestsModel.setTasksBattle -> self._setArray (line 15)
- BattleQuestsModel.getCurrentTimerDate -> self._getNumber (line 22)
- BattleQuestsModel.setCurrentTimerDate -> self._setNumber (line 25)
- BattleQuestsModel.getMissionsCompletedVisited -> self._getArray (line 28)
- BattleQuestsModel.setMissionsCompletedVisited -> self._setArray (line 31)
- BattleQuestsModel._initialize -> super()._initialize (line 34)
- BattleQuestsModel._initialize -> super (line 34)
- BattleQuestsModel._initialize -> self._addArrayProperty (line 35)
- BattleQuestsModel._initialize -> Array (line 35)
- BattleQuestsModel._initialize -> self._addNumberProperty (line 36)
- BattleQuestsModel._initialize -> self._addArrayProperty (line 37)
- BattleQuestsModel._initialize -> Array (line 37)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getArray [LOAD] (line 12)
- self._setArray [LOAD] (line 15)
- self._getNumber [LOAD] (line 22)
- self._setNumber [LOAD] (line 25)
- self._getArray [LOAD] (line 28)
- self._setArray [LOAD] (line 31)
- super()._initialize [LOAD] (line 34)
- self._addArrayProperty [LOAD] (line 35)
- self._addNumberProperty [LOAD] (line 36)
- self._addArrayProperty [LOAD] (line 37)

## Control flow and exception handling

- RETURN in BattleQuestsModel.getTasksBattle (line 12)
- RETURN in BattleQuestsModel.getTasksBattleType (line 19)
- RETURN in BattleQuestsModel.getCurrentTimerDate (line 22)
- RETURN in BattleQuestsModel.getMissionsCompletedVisited (line 28)

## Name references

- super in BattleQuestsModel.__init__ (line 9)
- BattleQuestsModel in BattleQuestsModel.__init__ (line 9)
- self in BattleQuestsModel.__init__ (line 9)
- properties in BattleQuestsModel.__init__ (line 9)
- commands in BattleQuestsModel.__init__ (line 9)
- self in BattleQuestsModel.getTasksBattle (line 12)
- self in BattleQuestsModel.setTasksBattle (line 15)
- value in BattleQuestsModel.setTasksBattle (line 15)
- QuestModel in BattleQuestsModel.getTasksBattleType (line 19)
- self in BattleQuestsModel.getCurrentTimerDate (line 22)
- self in BattleQuestsModel.setCurrentTimerDate (line 25)
- value in BattleQuestsModel.setCurrentTimerDate (line 25)
- self in BattleQuestsModel.getMissionsCompletedVisited (line 28)
- self in BattleQuestsModel.setMissionsCompletedVisited (line 31)
- value in BattleQuestsModel.setMissionsCompletedVisited (line 31)
- super in BattleQuestsModel._initialize (line 34)
- BattleQuestsModel in BattleQuestsModel._initialize (line 34)
- self in BattleQuestsModel._initialize (line 34)
- self in BattleQuestsModel._initialize (line 35)
- Array in BattleQuestsModel._initialize (line 35)
- self in BattleQuestsModel._initialize (line 36)
- self in BattleQuestsModel._initialize (line 37)
- Array in BattleQuestsModel._initialize (line 37)
