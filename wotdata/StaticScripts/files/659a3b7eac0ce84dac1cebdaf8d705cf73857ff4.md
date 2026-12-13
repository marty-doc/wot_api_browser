# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_by_place_model.py
- Source type: loose
- Package: 
- SHA-1: 12d20ea636ad1d5e7d5381240b79c24a95ef7d8a
- Status: **SOURCE_PARSED**
- Module: reward_points_by_place_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RewardPointsByPlaceModel — class (line 4)
  - Bases: ViewModel
- RewardPointsByPlaceModel.__slots__ — assignment (line 5)
- RewardPointsByPlaceModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- RewardPointsByPlaceModel.getPlace — method (line 10)
  - Arguments: self
- RewardPointsByPlaceModel.setPlace — method (line 13)
  - Arguments: self; value
- RewardPointsByPlaceModel.getPoints — method (line 16)
  - Arguments: self
- RewardPointsByPlaceModel.setPoints — method (line 19)
  - Arguments: self; value
- RewardPointsByPlaceModel.getExternalPoints — method (line 22)
  - Arguments: self
- RewardPointsByPlaceModel.setExternalPoints — method (line 25)
  - Arguments: self; value
- RewardPointsByPlaceModel._initialize — method (line 28)
  - Arguments: self

## Imports and inheritance

- reward_points_by_place_model -> frameworks.wulf (IMPORTS, line 2)
- reward_points_by_place_model.RewardPointsByPlaceModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- RewardPointsByPlaceModel.__init__ -> super().__init__ (line 8)
- RewardPointsByPlaceModel.__init__ -> super (line 8)
- RewardPointsByPlaceModel.getPlace -> self._getString (line 11)
- RewardPointsByPlaceModel.setPlace -> self._setString (line 14)
- RewardPointsByPlaceModel.getPoints -> self._getNumber (line 17)
- RewardPointsByPlaceModel.setPoints -> self._setNumber (line 20)
- RewardPointsByPlaceModel.getExternalPoints -> self._getNumber (line 23)
- RewardPointsByPlaceModel.setExternalPoints -> self._setNumber (line 26)
- RewardPointsByPlaceModel._initialize -> super()._initialize (line 29)
- RewardPointsByPlaceModel._initialize -> super (line 29)
- RewardPointsByPlaceModel._initialize -> self._addStringProperty (line 30)
- RewardPointsByPlaceModel._initialize -> self._addNumberProperty (line 31)
- RewardPointsByPlaceModel._initialize -> self._addNumberProperty (line 32)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getNumber [LOAD] (line 17)
- self._setNumber [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- super()._initialize [LOAD] (line 29)
- self._addStringProperty [LOAD] (line 30)
- self._addNumberProperty [LOAD] (line 31)
- self._addNumberProperty [LOAD] (line 32)

## Control flow and exception handling

- RETURN in RewardPointsByPlaceModel.getPlace (line 11)
- RETURN in RewardPointsByPlaceModel.getPoints (line 17)
- RETURN in RewardPointsByPlaceModel.getExternalPoints (line 23)

## Name references

- super in RewardPointsByPlaceModel.__init__ (line 8)
- RewardPointsByPlaceModel in RewardPointsByPlaceModel.__init__ (line 8)
- self in RewardPointsByPlaceModel.__init__ (line 8)
- properties in RewardPointsByPlaceModel.__init__ (line 8)
- commands in RewardPointsByPlaceModel.__init__ (line 8)
- self in RewardPointsByPlaceModel.getPlace (line 11)
- self in RewardPointsByPlaceModel.setPlace (line 14)
- value in RewardPointsByPlaceModel.setPlace (line 14)
- self in RewardPointsByPlaceModel.getPoints (line 17)
- self in RewardPointsByPlaceModel.setPoints (line 20)
- value in RewardPointsByPlaceModel.setPoints (line 20)
- self in RewardPointsByPlaceModel.getExternalPoints (line 23)
- self in RewardPointsByPlaceModel.setExternalPoints (line 26)
- value in RewardPointsByPlaceModel.setExternalPoints (line 26)
- super in RewardPointsByPlaceModel._initialize (line 29)
- RewardPointsByPlaceModel in RewardPointsByPlaceModel._initialize (line 29)
- self in RewardPointsByPlaceModel._initialize (line 29)
- self in RewardPointsByPlaceModel._initialize (line 30)
- self in RewardPointsByPlaceModel._initialize (line 31)
- self in RewardPointsByPlaceModel._initialize (line 32)
