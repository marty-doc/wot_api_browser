# Static script analysis

- Source: scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py
- Source type: loose
- Package: 
- SHA-1: 81b051940f099f1fc8c63964a4ad010e90746364
- Status: **SOURCE_PARSED**
- Module: difficulty_wave_rewards_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DifficultyWaveRewardsModel — class (line 5)
  - Bases: ViewModel
- DifficultyWaveRewardsModel.__slots__ — assignment (line 6)
- DifficultyWaveRewardsModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=4); Num(n=0)
- DifficultyWaveRewardsModel.getId — method (line 11)
  - Arguments: self
- DifficultyWaveRewardsModel.setId — method (line 14)
  - Arguments: self; value
- DifficultyWaveRewardsModel.getIndex — method (line 17)
  - Arguments: self
- DifficultyWaveRewardsModel.setIndex — method (line 20)
  - Arguments: self; value
- DifficultyWaveRewardsModel.getIsReceived — method (line 23)
  - Arguments: self
- DifficultyWaveRewardsModel.setIsReceived — method (line 26)
  - Arguments: self; value
- DifficultyWaveRewardsModel.getRewards — method (line 29)
  - Arguments: self
- DifficultyWaveRewardsModel.setRewards — method (line 32)
  - Arguments: self; value
- DifficultyWaveRewardsModel.getRewardsType — staticmethod (line 35)
  - Decorators: Name(id='staticmethod', ctx=Load())
- DifficultyWaveRewardsModel._initialize — method (line 39)
  - Arguments: self

## Imports and inheritance

- difficulty_wave_rewards_model -> frameworks.wulf (IMPORTS, line 2)
- difficulty_wave_rewards_model -> last_stand.gui.impl.gen.view_models.views.common.bonus_item_view_model (IMPORTS, line 3)
- difficulty_wave_rewards_model.DifficultyWaveRewardsModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- DifficultyWaveRewardsModel.__init__ -> super().__init__ (line 9)
- DifficultyWaveRewardsModel.__init__ -> super (line 9)
- DifficultyWaveRewardsModel.getId -> self._getString (line 12)
- DifficultyWaveRewardsModel.setId -> self._setString (line 15)
- DifficultyWaveRewardsModel.getIndex -> self._getNumber (line 18)
- DifficultyWaveRewardsModel.setIndex -> self._setNumber (line 21)
- DifficultyWaveRewardsModel.getIsReceived -> self._getBool (line 24)
- DifficultyWaveRewardsModel.setIsReceived -> self._setBool (line 27)
- DifficultyWaveRewardsModel.getRewards -> self._getArray (line 30)
- DifficultyWaveRewardsModel.setRewards -> self._setArray (line 33)
- DifficultyWaveRewardsModel._initialize -> super()._initialize (line 40)
- DifficultyWaveRewardsModel._initialize -> super (line 40)
- DifficultyWaveRewardsModel._initialize -> self._addStringProperty (line 41)
- DifficultyWaveRewardsModel._initialize -> self._addNumberProperty (line 42)
- DifficultyWaveRewardsModel._initialize -> self._addBoolProperty (line 43)
- DifficultyWaveRewardsModel._initialize -> self._addArrayProperty (line 44)
- DifficultyWaveRewardsModel._initialize -> Array (line 44)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getString [LOAD] (line 12)
- self._setString [LOAD] (line 15)
- self._getNumber [LOAD] (line 18)
- self._setNumber [LOAD] (line 21)
- self._getBool [LOAD] (line 24)
- self._setBool [LOAD] (line 27)
- self._getArray [LOAD] (line 30)
- self._setArray [LOAD] (line 33)
- super()._initialize [LOAD] (line 40)
- self._addStringProperty [LOAD] (line 41)
- self._addNumberProperty [LOAD] (line 42)
- self._addBoolProperty [LOAD] (line 43)
- self._addArrayProperty [LOAD] (line 44)

## Control flow and exception handling

- RETURN in DifficultyWaveRewardsModel.getId (line 12)
- RETURN in DifficultyWaveRewardsModel.getIndex (line 18)
- RETURN in DifficultyWaveRewardsModel.getIsReceived (line 24)
- RETURN in DifficultyWaveRewardsModel.getRewards (line 30)
- RETURN in DifficultyWaveRewardsModel.getRewardsType (line 37)

## Name references

- super in DifficultyWaveRewardsModel.__init__ (line 9)
- DifficultyWaveRewardsModel in DifficultyWaveRewardsModel.__init__ (line 9)
- self in DifficultyWaveRewardsModel.__init__ (line 9)
- properties in DifficultyWaveRewardsModel.__init__ (line 9)
- commands in DifficultyWaveRewardsModel.__init__ (line 9)
- self in DifficultyWaveRewardsModel.getId (line 12)
- self in DifficultyWaveRewardsModel.setId (line 15)
- value in DifficultyWaveRewardsModel.setId (line 15)
- self in DifficultyWaveRewardsModel.getIndex (line 18)
- self in DifficultyWaveRewardsModel.setIndex (line 21)
- value in DifficultyWaveRewardsModel.setIndex (line 21)
- self in DifficultyWaveRewardsModel.getIsReceived (line 24)
- self in DifficultyWaveRewardsModel.setIsReceived (line 27)
- value in DifficultyWaveRewardsModel.setIsReceived (line 27)
- self in DifficultyWaveRewardsModel.getRewards (line 30)
- self in DifficultyWaveRewardsModel.setRewards (line 33)
- value in DifficultyWaveRewardsModel.setRewards (line 33)
- BonusItemViewModel in DifficultyWaveRewardsModel.getRewardsType (line 37)
- super in DifficultyWaveRewardsModel._initialize (line 40)
- DifficultyWaveRewardsModel in DifficultyWaveRewardsModel._initialize (line 40)
- self in DifficultyWaveRewardsModel._initialize (line 40)
- self in DifficultyWaveRewardsModel._initialize (line 41)
- self in DifficultyWaveRewardsModel._initialize (line 42)
- self in DifficultyWaveRewardsModel._initialize (line 43)
- False in DifficultyWaveRewardsModel._initialize (line 43)
- self in DifficultyWaveRewardsModel._initialize (line 44)
- Array in DifficultyWaveRewardsModel._initialize (line 44)
