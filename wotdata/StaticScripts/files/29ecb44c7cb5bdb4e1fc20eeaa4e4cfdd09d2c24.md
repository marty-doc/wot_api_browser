# Static script analysis

- Source: scripts/client/comp7/gui/impl/gen/view_models/views/battle/ban_progression_model.py
- Source type: loose
- Package: 
- SHA-1: 5602de0d98fce6f2653774e8c400fd6ff9653a91
- Status: **SOURCE_PARSED**
- Module: ban_progression_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BanProgressionModel — class (line 5)
  - Bases: ViewModel
- BanProgressionModel.__slots__ — assignment (line 6)
- BanProgressionModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=4); Num(n=1)
- BanProgressionModel.getBanState — method (line 11)
  - Arguments: self
- BanProgressionModel.setBanState — method (line 14)
  - Arguments: self; value
- BanProgressionModel.getStartTimestamp — method (line 17)
  - Arguments: self
- BanProgressionModel.setStartTimestamp — method (line 20)
  - Arguments: self; value
- BanProgressionModel.getEndTimestamp — method (line 23)
  - Arguments: self
- BanProgressionModel.setEndTimestamp — method (line 26)
  - Arguments: self; value
- BanProgressionModel.getServerTimestamp — method (line 29)
  - Arguments: self
- BanProgressionModel.setServerTimestamp — method (line 32)
  - Arguments: self; value
- BanProgressionModel._initialize — method (line 35)
  - Arguments: self

## Imports and inheritance

- ban_progression_model -> comp7.gui.impl.gen.view_models.views.battle.enums (IMPORTS, line 2)
- ban_progression_model -> frameworks.wulf (IMPORTS, line 3)
- ban_progression_model.BanProgressionModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- BanProgressionModel.__init__ -> super().__init__ (line 9)
- BanProgressionModel.__init__ -> super (line 9)
- BanProgressionModel.getBanState -> BanState (line 12)
- BanProgressionModel.getBanState -> self._getString (line 12)
- BanProgressionModel.setBanState -> self._setString (line 15)
- BanProgressionModel.getStartTimestamp -> self._getNumber (line 18)
- BanProgressionModel.setStartTimestamp -> self._setNumber (line 21)
- BanProgressionModel.getEndTimestamp -> self._getNumber (line 24)
- BanProgressionModel.setEndTimestamp -> self._setNumber (line 27)
- BanProgressionModel.getServerTimestamp -> self._getNumber (line 30)
- BanProgressionModel.setServerTimestamp -> self._setNumber (line 33)
- BanProgressionModel._initialize -> super()._initialize (line 36)
- BanProgressionModel._initialize -> super (line 36)
- BanProgressionModel._initialize -> self._addStringProperty (line 37)
- BanProgressionModel._initialize -> self._addNumberProperty (line 38)
- BanProgressionModel._initialize -> self._addNumberProperty (line 39)
- BanProgressionModel._initialize -> self._addNumberProperty (line 40)
- BanProgressionModel._initialize -> self._addCommand (line 41)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getString [LOAD] (line 12)
- self._setString [LOAD] (line 15)
- value.value [LOAD] (line 15)
- self._getNumber [LOAD] (line 18)
- self._setNumber [LOAD] (line 21)
- self._getNumber [LOAD] (line 24)
- self._setNumber [LOAD] (line 27)
- self._getNumber [LOAD] (line 30)
- self._setNumber [LOAD] (line 33)
- super()._initialize [LOAD] (line 36)
- self._addStringProperty [LOAD] (line 37)
- self._addNumberProperty [LOAD] (line 38)
- self._addNumberProperty [LOAD] (line 39)
- self._addNumberProperty [LOAD] (line 40)
- self.pollServerTime [STORE] (line 41)
- self._addCommand [LOAD] (line 41)

## Control flow and exception handling

- RETURN in BanProgressionModel.getBanState (line 12)
- RETURN in BanProgressionModel.getStartTimestamp (line 18)
- RETURN in BanProgressionModel.getEndTimestamp (line 24)
- RETURN in BanProgressionModel.getServerTimestamp (line 30)
- ATTRIBUTE_ASSIGNMENT in BanProgressionModel._initialize (line 41)

## Name references

- super in BanProgressionModel.__init__ (line 9)
- BanProgressionModel in BanProgressionModel.__init__ (line 9)
- self in BanProgressionModel.__init__ (line 9)
- properties in BanProgressionModel.__init__ (line 9)
- commands in BanProgressionModel.__init__ (line 9)
- BanState in BanProgressionModel.getBanState (line 12)
- self in BanProgressionModel.getBanState (line 12)
- self in BanProgressionModel.setBanState (line 15)
- value in BanProgressionModel.setBanState (line 15)
- self in BanProgressionModel.getStartTimestamp (line 18)
- self in BanProgressionModel.setStartTimestamp (line 21)
- value in BanProgressionModel.setStartTimestamp (line 21)
- self in BanProgressionModel.getEndTimestamp (line 24)
- self in BanProgressionModel.setEndTimestamp (line 27)
- value in BanProgressionModel.setEndTimestamp (line 27)
- self in BanProgressionModel.getServerTimestamp (line 30)
- self in BanProgressionModel.setServerTimestamp (line 33)
- value in BanProgressionModel.setServerTimestamp (line 33)
- super in BanProgressionModel._initialize (line 36)
- BanProgressionModel in BanProgressionModel._initialize (line 36)
- self in BanProgressionModel._initialize (line 36)
- self in BanProgressionModel._initialize (line 37)
- self in BanProgressionModel._initialize (line 38)
- self in BanProgressionModel._initialize (line 39)
- self in BanProgressionModel._initialize (line 40)
- self in BanProgressionModel._initialize (line 41)
- self in BanProgressionModel._initialize (line 41)
