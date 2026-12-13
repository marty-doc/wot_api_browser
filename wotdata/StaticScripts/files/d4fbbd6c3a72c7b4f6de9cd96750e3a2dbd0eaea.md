# Static script analysis

- Source: scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.pyc
- Source type: loose
- Package: 
- SHA-1: 9d25710b47d831ba162842ad9e34d52732801c74
- Status: **BYTECODE_DECOMPILED**
- Module: progression_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ProgressionStatus — class (line 7)
  - Bases: IntEnum
- ProgressionStatus.DISABLED — assignment (line 8)
- ProgressionStatus.ACTIVE — assignment (line 9)
- ProgressionModel — class (line 12)
  - Bases: ViewModel
- ProgressionModel.__slots__ — assignment (line 13)
- ProgressionModel.__init__ — method (line 15)
  - Arguments: self; properties; commands
  - Defaults: Num(n=13); Num(n=2)
- ProgressionModel.leaderBoard — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProgressionModel.getLeaderBoardType — staticmethod (line 22)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ProgressionModel.eventInfo — property (line 26)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProgressionModel.getEventInfoType — staticmethod (line 30)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ProgressionModel.getStatus — method (line 34)
  - Arguments: self
- ProgressionModel.setStatus — method (line 37)
  - Arguments: self; value
- ProgressionModel.getStage — method (line 40)
  - Arguments: self
- ProgressionModel.setStage — method (line 43)
  - Arguments: self; value
- ProgressionModel.getPrevStage — method (line 46)
  - Arguments: self
- ProgressionModel.setPrevStage — method (line 49)
  - Arguments: self; value
- ProgressionModel.getCurPoints — method (line 52)
  - Arguments: self
- ProgressionModel.setCurPoints — method (line 55)
  - Arguments: self; value
- ProgressionModel.getPrevPoints — method (line 58)
  - Arguments: self
- ProgressionModel.setPrevPoints — method (line 61)
  - Arguments: self; value
- ProgressionModel.getStageProgress — method (line 64)
  - Arguments: self
- ProgressionModel.setStageProgress — method (line 67)
  - Arguments: self; value
- ProgressionModel.getPrevStageProgress — method (line 70)
  - Arguments: self
- ProgressionModel.setPrevStageProgress — method (line 73)
  - Arguments: self; value
- ProgressionModel.getStagePoints — method (line 76)
  - Arguments: self
- ProgressionModel.setStagePoints — method (line 79)
  - Arguments: self; value
- ProgressionModel.getPrevStagePoints — method (line 82)
  - Arguments: self
- ProgressionModel.setPrevStagePoints — method (line 85)
  - Arguments: self; value
- ProgressionModel.getIsCompleted — method (line 88)
  - Arguments: self
- ProgressionModel.setIsCompleted — method (line 91)
  - Arguments: self; value
- ProgressionModel.getTimeTillEnd — method (line 94)
  - Arguments: self
- ProgressionModel.setTimeTillEnd — method (line 97)
  - Arguments: self; value
- ProgressionModel._initialize — method (line 100)
  - Arguments: self

## Imports and inheritance

- progression_model -> enum (IMPORTS, line 2)
- progression_model -> frameworks.wulf (IMPORTS, line 3)
- progression_model -> battle_royale.gui.impl.gen.view_models.views.lobby.tooltips.leaderboard_reward_tooltip_model (IMPORTS, line 4)
- progression_model -> battle_royale.gui.impl.gen.view_models.views.lobby.views.battle_royale_event_model (IMPORTS, line 5)
- progression_model.ProgressionStatus -> IntEnum (INHERITS, line 7)
- progression_model.ProgressionModel -> ViewModel (INHERITS, line 12)

## Function and method calls

- ProgressionModel.__init__ -> super().__init__ (line 16)
- ProgressionModel.__init__ -> super (line 16)
- ProgressionModel.leaderBoard -> self._getViewModel (line 20)
- ProgressionModel.eventInfo -> self._getViewModel (line 28)
- ProgressionModel.getStatus -> ProgressionStatus (line 35)
- ProgressionModel.getStatus -> self._getNumber (line 35)
- ProgressionModel.setStatus -> self._setNumber (line 38)
- ProgressionModel.getStage -> self._getNumber (line 41)
- ProgressionModel.setStage -> self._setNumber (line 44)
- ProgressionModel.getPrevStage -> self._getNumber (line 47)
- ProgressionModel.setPrevStage -> self._setNumber (line 50)
- ProgressionModel.getCurPoints -> self._getNumber (line 53)
- ProgressionModel.setCurPoints -> self._setNumber (line 56)
- ProgressionModel.getPrevPoints -> self._getNumber (line 59)
- ProgressionModel.setPrevPoints -> self._setNumber (line 62)
- ProgressionModel.getStageProgress -> self._getNumber (line 65)
- ProgressionModel.setStageProgress -> self._setNumber (line 68)
- ProgressionModel.getPrevStageProgress -> self._getNumber (line 71)
- ProgressionModel.setPrevStageProgress -> self._setNumber (line 74)
- ProgressionModel.getStagePoints -> self._getNumber (line 77)
- ProgressionModel.setStagePoints -> self._setNumber (line 80)
- ProgressionModel.getPrevStagePoints -> self._getNumber (line 83)
- ProgressionModel.setPrevStagePoints -> self._setNumber (line 86)
- ProgressionModel.getIsCompleted -> self._getBool (line 89)
- ProgressionModel.setIsCompleted -> self._setBool (line 92)
- ProgressionModel.getTimeTillEnd -> self._getNumber (line 95)
- ProgressionModel.setTimeTillEnd -> self._setNumber (line 98)
- ProgressionModel._initialize -> super()._initialize (line 101)
- ProgressionModel._initialize -> super (line 101)
- ProgressionModel._initialize -> self._addViewModelProperty (line 102)
- ProgressionModel._initialize -> LeaderboardRewardTooltipModel (line 102)
- ProgressionModel._initialize -> self._addViewModelProperty (line 103)
- ProgressionModel._initialize -> BattleRoyaleEventModel (line 103)
- ProgressionModel._initialize -> self._addNumberProperty (line 104)
- ProgressionModel._initialize -> self._addNumberProperty (line 105)
- ProgressionModel._initialize -> self._addNumberProperty (line 106)
- ProgressionModel._initialize -> self._addNumberProperty (line 107)
- ProgressionModel._initialize -> self._addNumberProperty (line 108)
- ProgressionModel._initialize -> self._addNumberProperty (line 109)
- ProgressionModel._initialize -> self._addNumberProperty (line 110)
- ProgressionModel._initialize -> self._addNumberProperty (line 111)
- ProgressionModel._initialize -> self._addNumberProperty (line 112)
- ProgressionModel._initialize -> self._addBoolProperty (line 113)
- ProgressionModel._initialize -> self._addNumberProperty (line 114)
- ProgressionModel._initialize -> self._addCommand (line 115)
- ProgressionModel._initialize -> self._addCommand (line 116)

## Attribute access

- super().__init__ [LOAD] (line 16)
- self._getViewModel [LOAD] (line 20)
- self._getViewModel [LOAD] (line 28)
- self._getNumber [LOAD] (line 35)
- self._setNumber [LOAD] (line 38)
- value.value [LOAD] (line 38)
- self._getNumber [LOAD] (line 41)
- self._setNumber [LOAD] (line 44)
- self._getNumber [LOAD] (line 47)
- self._setNumber [LOAD] (line 50)
- self._getNumber [LOAD] (line 53)
- self._setNumber [LOAD] (line 56)
- self._getNumber [LOAD] (line 59)
- self._setNumber [LOAD] (line 62)
- self._getNumber [LOAD] (line 65)
- self._setNumber [LOAD] (line 68)
- self._getNumber [LOAD] (line 71)
- self._setNumber [LOAD] (line 74)
- self._getNumber [LOAD] (line 77)
- self._setNumber [LOAD] (line 80)
- self._getNumber [LOAD] (line 83)
- self._setNumber [LOAD] (line 86)
- self._getBool [LOAD] (line 89)
- self._setBool [LOAD] (line 92)
- self._getNumber [LOAD] (line 95)
- self._setNumber [LOAD] (line 98)
- super()._initialize [LOAD] (line 101)
- self._addViewModelProperty [LOAD] (line 102)
- self._addViewModelProperty [LOAD] (line 103)
- self._addNumberProperty [LOAD] (line 104)
- ProgressionStatus.DISABLED.value [LOAD] (line 104)
- ProgressionStatus.DISABLED [LOAD] (line 104)
- self._addNumberProperty [LOAD] (line 105)
- self._addNumberProperty [LOAD] (line 106)
- self._addNumberProperty [LOAD] (line 107)
- self._addNumberProperty [LOAD] (line 108)
- self._addNumberProperty [LOAD] (line 109)
- self._addNumberProperty [LOAD] (line 110)
- self._addNumberProperty [LOAD] (line 111)
- self._addNumberProperty [LOAD] (line 112)
- self._addBoolProperty [LOAD] (line 113)
- self._addNumberProperty [LOAD] (line 114)
- self.showProgression [STORE] (line 115)
- self._addCommand [LOAD] (line 115)
- self.onProgressionAnimationCompleted [STORE] (line 116)
- self._addCommand [LOAD] (line 116)

## Control flow and exception handling

- RETURN in ProgressionModel.leaderBoard (line 20)
- RETURN in ProgressionModel.getLeaderBoardType (line 24)
- RETURN in ProgressionModel.eventInfo (line 28)
- RETURN in ProgressionModel.getEventInfoType (line 32)
- RETURN in ProgressionModel.getStatus (line 35)
- RETURN in ProgressionModel.getStage (line 41)
- RETURN in ProgressionModel.getPrevStage (line 47)
- RETURN in ProgressionModel.getCurPoints (line 53)
- RETURN in ProgressionModel.getPrevPoints (line 59)
- RETURN in ProgressionModel.getStageProgress (line 65)
- RETURN in ProgressionModel.getPrevStageProgress (line 71)
- RETURN in ProgressionModel.getStagePoints (line 77)
- RETURN in ProgressionModel.getPrevStagePoints (line 83)
- RETURN in ProgressionModel.getIsCompleted (line 89)
- RETURN in ProgressionModel.getTimeTillEnd (line 95)
- ATTRIBUTE_ASSIGNMENT in ProgressionModel._initialize (line 115)
- ATTRIBUTE_ASSIGNMENT in ProgressionModel._initialize (line 116)

## Name references

- super in ProgressionModel.__init__ (line 16)
- ProgressionModel in ProgressionModel.__init__ (line 16)
- self in ProgressionModel.__init__ (line 16)
- properties in ProgressionModel.__init__ (line 16)
- commands in ProgressionModel.__init__ (line 16)
- self in ProgressionModel.leaderBoard (line 20)
- LeaderboardRewardTooltipModel in ProgressionModel.getLeaderBoardType (line 24)
- self in ProgressionModel.eventInfo (line 28)
- BattleRoyaleEventModel in ProgressionModel.getEventInfoType (line 32)
- ProgressionStatus in ProgressionModel.getStatus (line 35)
- self in ProgressionModel.getStatus (line 35)
- self in ProgressionModel.setStatus (line 38)
- value in ProgressionModel.setStatus (line 38)
- self in ProgressionModel.getStage (line 41)
- self in ProgressionModel.setStage (line 44)
- value in ProgressionModel.setStage (line 44)
- self in ProgressionModel.getPrevStage (line 47)
- self in ProgressionModel.setPrevStage (line 50)
- value in ProgressionModel.setPrevStage (line 50)
- self in ProgressionModel.getCurPoints (line 53)
- self in ProgressionModel.setCurPoints (line 56)
- value in ProgressionModel.setCurPoints (line 56)
- self in ProgressionModel.getPrevPoints (line 59)
- self in ProgressionModel.setPrevPoints (line 62)
- value in ProgressionModel.setPrevPoints (line 62)
- self in ProgressionModel.getStageProgress (line 65)
- self in ProgressionModel.setStageProgress (line 68)
- value in ProgressionModel.setStageProgress (line 68)
- self in ProgressionModel.getPrevStageProgress (line 71)
- self in ProgressionModel.setPrevStageProgress (line 74)
- value in ProgressionModel.setPrevStageProgress (line 74)
- self in ProgressionModel.getStagePoints (line 77)
- self in ProgressionModel.setStagePoints (line 80)
- value in ProgressionModel.setStagePoints (line 80)
- self in ProgressionModel.getPrevStagePoints (line 83)
- self in ProgressionModel.setPrevStagePoints (line 86)
- value in ProgressionModel.setPrevStagePoints (line 86)
- self in ProgressionModel.getIsCompleted (line 89)
- self in ProgressionModel.setIsCompleted (line 92)
- value in ProgressionModel.setIsCompleted (line 92)
- self in ProgressionModel.getTimeTillEnd (line 95)
- self in ProgressionModel.setTimeTillEnd (line 98)
- value in ProgressionModel.setTimeTillEnd (line 98)
- super in ProgressionModel._initialize (line 101)
- ProgressionModel in ProgressionModel._initialize (line 101)
- self in ProgressionModel._initialize (line 101)
- self in ProgressionModel._initialize (line 102)
- LeaderboardRewardTooltipModel in ProgressionModel._initialize (line 102)
- self in ProgressionModel._initialize (line 103)
- BattleRoyaleEventModel in ProgressionModel._initialize (line 103)
- self in ProgressionModel._initialize (line 104)
- ProgressionStatus in ProgressionModel._initialize (line 104)
- self in ProgressionModel._initialize (line 105)
- self in ProgressionModel._initialize (line 106)
- self in ProgressionModel._initialize (line 107)
- self in ProgressionModel._initialize (line 108)
- self in ProgressionModel._initialize (line 109)
- self in ProgressionModel._initialize (line 110)
- self in ProgressionModel._initialize (line 111)
- self in ProgressionModel._initialize (line 112)
- self in ProgressionModel._initialize (line 113)
- False in ProgressionModel._initialize (line 113)
- self in ProgressionModel._initialize (line 114)
- self in ProgressionModel._initialize (line 115)
- self in ProgressionModel._initialize (line 115)
- self in ProgressionModel._initialize (line 116)
- self in ProgressionModel._initialize (line 116)
