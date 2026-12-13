# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/mastery_progression_reward_level_model.py
- Source type: loose
- Package: 
- SHA-1: a9db2ac0268922e29283f96bf1d234b84fe0a57d
- Status: **SOURCE_PARSED**
- Module: mastery_progression_reward_level_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MasteryProgressionRewardLevelModel — class (line 5)
  - Bases: ViewModel
- MasteryProgressionRewardLevelModel.__slots__ — assignment (line 6)
- MasteryProgressionRewardLevelModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- MasteryProgressionRewardLevelModel.getProgress — method (line 11)
  - Arguments: self
- MasteryProgressionRewardLevelModel.setProgress — method (line 14)
  - Arguments: self; value
- MasteryProgressionRewardLevelModel.getRewards — method (line 17)
  - Arguments: self
- MasteryProgressionRewardLevelModel.setRewards — method (line 20)
  - Arguments: self; value
- MasteryProgressionRewardLevelModel.getRewardsType — staticmethod (line 23)
  - Decorators: Name(id='staticmethod', ctx=Load())
- MasteryProgressionRewardLevelModel._initialize — method (line 27)
  - Arguments: self

## Imports and inheritance

- mastery_progression_reward_level_model -> frameworks.wulf (IMPORTS, line 2)
- mastery_progression_reward_level_model -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.mastery_reward_item_model (IMPORTS, line 3)
- mastery_progression_reward_level_model.MasteryProgressionRewardLevelModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- MasteryProgressionRewardLevelModel.__init__ -> super().__init__ (line 9)
- MasteryProgressionRewardLevelModel.__init__ -> super (line 9)
- MasteryProgressionRewardLevelModel.getProgress -> self._getNumber (line 12)
- MasteryProgressionRewardLevelModel.setProgress -> self._setNumber (line 15)
- MasteryProgressionRewardLevelModel.getRewards -> self._getArray (line 18)
- MasteryProgressionRewardLevelModel.setRewards -> self._setArray (line 21)
- MasteryProgressionRewardLevelModel._initialize -> super()._initialize (line 28)
- MasteryProgressionRewardLevelModel._initialize -> super (line 28)
- MasteryProgressionRewardLevelModel._initialize -> self._addNumberProperty (line 29)
- MasteryProgressionRewardLevelModel._initialize -> self._addArrayProperty (line 30)
- MasteryProgressionRewardLevelModel._initialize -> Array (line 30)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getNumber [LOAD] (line 12)
- self._setNumber [LOAD] (line 15)
- self._getArray [LOAD] (line 18)
- self._setArray [LOAD] (line 21)
- super()._initialize [LOAD] (line 28)
- self._addNumberProperty [LOAD] (line 29)
- self._addArrayProperty [LOAD] (line 30)

## Control flow and exception handling

- RETURN in MasteryProgressionRewardLevelModel.getProgress (line 12)
- RETURN in MasteryProgressionRewardLevelModel.getRewards (line 18)
- RETURN in MasteryProgressionRewardLevelModel.getRewardsType (line 25)

## Name references

- super in MasteryProgressionRewardLevelModel.__init__ (line 9)
- MasteryProgressionRewardLevelModel in MasteryProgressionRewardLevelModel.__init__ (line 9)
- self in MasteryProgressionRewardLevelModel.__init__ (line 9)
- properties in MasteryProgressionRewardLevelModel.__init__ (line 9)
- commands in MasteryProgressionRewardLevelModel.__init__ (line 9)
- self in MasteryProgressionRewardLevelModel.getProgress (line 12)
- self in MasteryProgressionRewardLevelModel.setProgress (line 15)
- value in MasteryProgressionRewardLevelModel.setProgress (line 15)
- self in MasteryProgressionRewardLevelModel.getRewards (line 18)
- self in MasteryProgressionRewardLevelModel.setRewards (line 21)
- value in MasteryProgressionRewardLevelModel.setRewards (line 21)
- MasteryRewardItemModel in MasteryProgressionRewardLevelModel.getRewardsType (line 25)
- super in MasteryProgressionRewardLevelModel._initialize (line 28)
- MasteryProgressionRewardLevelModel in MasteryProgressionRewardLevelModel._initialize (line 28)
- self in MasteryProgressionRewardLevelModel._initialize (line 28)
- self in MasteryProgressionRewardLevelModel._initialize (line 29)
- self in MasteryProgressionRewardLevelModel._initialize (line 30)
- Array in MasteryProgressionRewardLevelModel._initialize (line 30)
