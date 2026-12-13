# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/rewards_selection_view_model.py
- Source type: loose
- Package: 
- SHA-1: a50cd6f8838e4e6148343c6d8effbf2f1f306105
- Status: **SOURCE_PARSED**
- Module: rewards_selection_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RewardsSelectionViewModel — class (line 4)
  - Bases: SelectableRewardBaseModel
- RewardsSelectionViewModel.__slots__ — assignment (line 5)
- RewardsSelectionViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- RewardsSelectionViewModel.getLevel — method (line 10)
  - Arguments: self
- RewardsSelectionViewModel.setLevel — method (line 13)
  - Arguments: self; value
- RewardsSelectionViewModel.getChapterID — method (line 16)
  - Arguments: self
- RewardsSelectionViewModel.setChapterID — method (line 19)
  - Arguments: self; value
- RewardsSelectionViewModel.getIsExtra — method (line 22)
  - Arguments: self
- RewardsSelectionViewModel.setIsExtra — method (line 25)
  - Arguments: self; value
- RewardsSelectionViewModel.getIsHoliday — method (line 28)
  - Arguments: self
- RewardsSelectionViewModel.setIsHoliday — method (line 31)
  - Arguments: self; value
- RewardsSelectionViewModel._initialize — method (line 34)
  - Arguments: self

## Imports and inheritance

- rewards_selection_view_model -> gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model (IMPORTS, line 2)
- rewards_selection_view_model.RewardsSelectionViewModel -> SelectableRewardBaseModel (INHERITS, line 4)

## Function and method calls

- RewardsSelectionViewModel.__init__ -> super().__init__ (line 8)
- RewardsSelectionViewModel.__init__ -> super (line 8)
- RewardsSelectionViewModel.getLevel -> self._getNumber (line 11)
- RewardsSelectionViewModel.setLevel -> self._setNumber (line 14)
- RewardsSelectionViewModel.getChapterID -> self._getNumber (line 17)
- RewardsSelectionViewModel.setChapterID -> self._setNumber (line 20)
- RewardsSelectionViewModel.getIsExtra -> self._getBool (line 23)
- RewardsSelectionViewModel.setIsExtra -> self._setBool (line 26)
- RewardsSelectionViewModel.getIsHoliday -> self._getBool (line 29)
- RewardsSelectionViewModel.setIsHoliday -> self._setBool (line 32)
- RewardsSelectionViewModel._initialize -> super()._initialize (line 35)
- RewardsSelectionViewModel._initialize -> super (line 35)
- RewardsSelectionViewModel._initialize -> self._addNumberProperty (line 36)
- RewardsSelectionViewModel._initialize -> self._addNumberProperty (line 37)
- RewardsSelectionViewModel._initialize -> self._addBoolProperty (line 38)
- RewardsSelectionViewModel._initialize -> self._addBoolProperty (line 39)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getNumber [LOAD] (line 17)
- self._setNumber [LOAD] (line 20)
- self._getBool [LOAD] (line 23)
- self._setBool [LOAD] (line 26)
- self._getBool [LOAD] (line 29)
- self._setBool [LOAD] (line 32)
- super()._initialize [LOAD] (line 35)
- self._addNumberProperty [LOAD] (line 36)
- self._addNumberProperty [LOAD] (line 37)
- self._addBoolProperty [LOAD] (line 38)
- self._addBoolProperty [LOAD] (line 39)

## Control flow and exception handling

- RETURN in RewardsSelectionViewModel.getLevel (line 11)
- RETURN in RewardsSelectionViewModel.getChapterID (line 17)
- RETURN in RewardsSelectionViewModel.getIsExtra (line 23)
- RETURN in RewardsSelectionViewModel.getIsHoliday (line 29)

## Name references

- super in RewardsSelectionViewModel.__init__ (line 8)
- RewardsSelectionViewModel in RewardsSelectionViewModel.__init__ (line 8)
- self in RewardsSelectionViewModel.__init__ (line 8)
- properties in RewardsSelectionViewModel.__init__ (line 8)
- commands in RewardsSelectionViewModel.__init__ (line 8)
- self in RewardsSelectionViewModel.getLevel (line 11)
- self in RewardsSelectionViewModel.setLevel (line 14)
- value in RewardsSelectionViewModel.setLevel (line 14)
- self in RewardsSelectionViewModel.getChapterID (line 17)
- self in RewardsSelectionViewModel.setChapterID (line 20)
- value in RewardsSelectionViewModel.setChapterID (line 20)
- self in RewardsSelectionViewModel.getIsExtra (line 23)
- self in RewardsSelectionViewModel.setIsExtra (line 26)
- value in RewardsSelectionViewModel.setIsExtra (line 26)
- self in RewardsSelectionViewModel.getIsHoliday (line 29)
- self in RewardsSelectionViewModel.setIsHoliday (line 32)
- value in RewardsSelectionViewModel.setIsHoliday (line 32)
- super in RewardsSelectionViewModel._initialize (line 35)
- RewardsSelectionViewModel in RewardsSelectionViewModel._initialize (line 35)
- self in RewardsSelectionViewModel._initialize (line 35)
- self in RewardsSelectionViewModel._initialize (line 36)
- self in RewardsSelectionViewModel._initialize (line 37)
- self in RewardsSelectionViewModel._initialize (line 38)
- False in RewardsSelectionViewModel._initialize (line 38)
- self in RewardsSelectionViewModel._initialize (line 39)
- False in RewardsSelectionViewModel._initialize (line 39)
