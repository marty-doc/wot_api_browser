# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/reward_progress/epic_quest_progress.pyc
- Source type: loose
- Package: 
- SHA-1: 6792baf3e4b0809dac294cc521018cdd9d31dd6e
- Status: **BYTECODE_DECOMPILED**
- Module: epic_quest_progress

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EpicQuestProgress — class (line 6)
  - Bases: QuestProgressModel
- EpicQuestProgress.__slots__ — assignment (line 7)
- EpicQuestProgress.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=1)
- EpicQuestProgress.getBonuses — method (line 12)
  - Arguments: self
- EpicQuestProgress.setBonuses — method (line 15)
  - Arguments: self; value
- EpicQuestProgress.getBonusesType — staticmethod (line 18)
  - Decorators: Name(id='staticmethod', ctx=Load())
- EpicQuestProgress.getWinBackTimeLeft — method (line 22)
  - Arguments: self
- EpicQuestProgress.setWinBackTimeLeft — method (line 25)
  - Arguments: self; value
- EpicQuestProgress._initialize — method (line 28)
  - Arguments: self

## Imports and inheritance

- epic_quest_progress -> frameworks.wulf (IMPORTS, line 2)
- epic_quest_progress -> gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.reward_progress.epic_quests_bonus_model (IMPORTS, line 3)
- epic_quest_progress -> gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.reward_progress.quest_progress_model (IMPORTS, line 4)
- epic_quest_progress.EpicQuestProgress -> QuestProgressModel (INHERITS, line 6)

## Function and method calls

- EpicQuestProgress.__init__ -> super().__init__ (line 10)
- EpicQuestProgress.__init__ -> super (line 10)
- EpicQuestProgress.getBonuses -> self._getArray (line 13)
- EpicQuestProgress.setBonuses -> self._setArray (line 16)
- EpicQuestProgress.getWinBackTimeLeft -> self._getNumber (line 23)
- EpicQuestProgress.setWinBackTimeLeft -> self._setNumber (line 26)
- EpicQuestProgress._initialize -> super()._initialize (line 29)
- EpicQuestProgress._initialize -> super (line 29)
- EpicQuestProgress._initialize -> self._addArrayProperty (line 30)
- EpicQuestProgress._initialize -> Array (line 30)
- EpicQuestProgress._initialize -> self._addNumberProperty (line 31)
- EpicQuestProgress._initialize -> self._addCommand (line 32)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getArray [LOAD] (line 13)
- self._setArray [LOAD] (line 16)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- super()._initialize [LOAD] (line 29)
- self._addArrayProperty [LOAD] (line 30)
- self._addNumberProperty [LOAD] (line 31)
- self.onTakeWinBackReward [STORE] (line 32)
- self._addCommand [LOAD] (line 32)

## Control flow and exception handling

- RETURN in EpicQuestProgress.getBonuses (line 13)
- RETURN in EpicQuestProgress.getBonusesType (line 20)
- RETURN in EpicQuestProgress.getWinBackTimeLeft (line 23)
- ATTRIBUTE_ASSIGNMENT in EpicQuestProgress._initialize (line 32)

## Name references

- super in EpicQuestProgress.__init__ (line 10)
- EpicQuestProgress in EpicQuestProgress.__init__ (line 10)
- self in EpicQuestProgress.__init__ (line 10)
- properties in EpicQuestProgress.__init__ (line 10)
- commands in EpicQuestProgress.__init__ (line 10)
- self in EpicQuestProgress.getBonuses (line 13)
- self in EpicQuestProgress.setBonuses (line 16)
- value in EpicQuestProgress.setBonuses (line 16)
- EpicQuestsBonusModel in EpicQuestProgress.getBonusesType (line 20)
- self in EpicQuestProgress.getWinBackTimeLeft (line 23)
- self in EpicQuestProgress.setWinBackTimeLeft (line 26)
- value in EpicQuestProgress.setWinBackTimeLeft (line 26)
- super in EpicQuestProgress._initialize (line 29)
- EpicQuestProgress in EpicQuestProgress._initialize (line 29)
- self in EpicQuestProgress._initialize (line 29)
- self in EpicQuestProgress._initialize (line 30)
- Array in EpicQuestProgress._initialize (line 30)
- self in EpicQuestProgress._initialize (line 31)
- self in EpicQuestProgress._initialize (line 32)
- self in EpicQuestProgress._initialize (line 32)
