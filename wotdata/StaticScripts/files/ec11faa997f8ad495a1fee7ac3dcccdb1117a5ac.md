# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/personal_reserves/reserves_entry_point_model.py
- Source type: loose
- Package: 
- SHA-1: b606e626d23ae89af51deba1df0079307eaf3eda
- Status: **SOURCE_PARSED**
- Module: reserves_entry_point_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ReservesEntryPointModel — class (line 6)
  - Bases: ViewModel
- ReservesEntryPointModel.__slots__ — assignment (line 7)
- ReservesEntryPointModel.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=1)
- ReservesEntryPointModel.getReserves — method (line 12)
  - Arguments: self
- ReservesEntryPointModel.setReserves — method (line 15)
  - Arguments: self; value
- ReservesEntryPointModel.getReservesType — staticmethod (line 18)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ReservesEntryPointModel.getTotalReserves — method (line 22)
  - Arguments: self
- ReservesEntryPointModel.setTotalReserves — method (line 25)
  - Arguments: self; value
- ReservesEntryPointModel.getTotalLimitedReserves — method (line 28)
  - Arguments: self
- ReservesEntryPointModel.setTotalLimitedReserves — method (line 31)
  - Arguments: self; value
- ReservesEntryPointModel.getIsClanMember — method (line 34)
  - Arguments: self
- ReservesEntryPointModel.setIsClanMember — method (line 37)
  - Arguments: self; value
- ReservesEntryPointModel.getDisabledCategories — method (line 40)
  - Arguments: self
- ReservesEntryPointModel.setDisabledCategories — method (line 43)
  - Arguments: self; value
- ReservesEntryPointModel.getDisabledCategoriesType — staticmethod (line 46)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ReservesEntryPointModel.getExpiringReserveWillExpireSoon — method (line 50)
  - Arguments: self
- ReservesEntryPointModel.setExpiringReserveWillExpireSoon — method (line 53)
  - Arguments: self; value
- ReservesEntryPointModel._initialize — method (line 56)
  - Arguments: self

## Imports and inheritance

- reserves_entry_point_model -> frameworks.wulf (IMPORTS, line 2)
- reserves_entry_point_model -> gui.impl.gen.view_models.common.personal_reserves.booster_model (IMPORTS, line 3)
- reserves_entry_point_model -> gui.impl.gen.view_models.views.lobby.personal_reserves.disabled_category (IMPORTS, line 4)
- reserves_entry_point_model.ReservesEntryPointModel -> ViewModel (INHERITS, line 6)

## Function and method calls

- ReservesEntryPointModel.__init__ -> super().__init__ (line 10)
- ReservesEntryPointModel.__init__ -> super (line 10)
- ReservesEntryPointModel.getReserves -> self._getArray (line 13)
- ReservesEntryPointModel.setReserves -> self._setArray (line 16)
- ReservesEntryPointModel.getTotalReserves -> self._getNumber (line 23)
- ReservesEntryPointModel.setTotalReserves -> self._setNumber (line 26)
- ReservesEntryPointModel.getTotalLimitedReserves -> self._getNumber (line 29)
- ReservesEntryPointModel.setTotalLimitedReserves -> self._setNumber (line 32)
- ReservesEntryPointModel.getIsClanMember -> self._getBool (line 35)
- ReservesEntryPointModel.setIsClanMember -> self._setBool (line 38)
- ReservesEntryPointModel.getDisabledCategories -> self._getArray (line 41)
- ReservesEntryPointModel.setDisabledCategories -> self._setArray (line 44)
- ReservesEntryPointModel.getExpiringReserveWillExpireSoon -> self._getBool (line 51)
- ReservesEntryPointModel.setExpiringReserveWillExpireSoon -> self._setBool (line 54)
- ReservesEntryPointModel._initialize -> super()._initialize (line 57)
- ReservesEntryPointModel._initialize -> super (line 57)
- ReservesEntryPointModel._initialize -> self._addArrayProperty (line 58)
- ReservesEntryPointModel._initialize -> Array (line 58)
- ReservesEntryPointModel._initialize -> self._addNumberProperty (line 59)
- ReservesEntryPointModel._initialize -> self._addNumberProperty (line 60)
- ReservesEntryPointModel._initialize -> self._addBoolProperty (line 61)
- ReservesEntryPointModel._initialize -> self._addArrayProperty (line 62)
- ReservesEntryPointModel._initialize -> Array (line 62)
- ReservesEntryPointModel._initialize -> self._addBoolProperty (line 63)
- ReservesEntryPointModel._initialize -> self._addCommand (line 64)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getArray [LOAD] (line 13)
- self._setArray [LOAD] (line 16)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- self._getNumber [LOAD] (line 29)
- self._setNumber [LOAD] (line 32)
- self._getBool [LOAD] (line 35)
- self._setBool [LOAD] (line 38)
- self._getArray [LOAD] (line 41)
- self._setArray [LOAD] (line 44)
- self._getBool [LOAD] (line 51)
- self._setBool [LOAD] (line 54)
- super()._initialize [LOAD] (line 57)
- self._addArrayProperty [LOAD] (line 58)
- self._addNumberProperty [LOAD] (line 59)
- self._addNumberProperty [LOAD] (line 60)
- self._addBoolProperty [LOAD] (line 61)
- self._addArrayProperty [LOAD] (line 62)
- self._addBoolProperty [LOAD] (line 63)
- self.openBoosterNavigation [STORE] (line 64)
- self._addCommand [LOAD] (line 64)

## Control flow and exception handling

- RETURN in ReservesEntryPointModel.getReserves (line 13)
- RETURN in ReservesEntryPointModel.getReservesType (line 20)
- RETURN in ReservesEntryPointModel.getTotalReserves (line 23)
- RETURN in ReservesEntryPointModel.getTotalLimitedReserves (line 29)
- RETURN in ReservesEntryPointModel.getIsClanMember (line 35)
- RETURN in ReservesEntryPointModel.getDisabledCategories (line 41)
- RETURN in ReservesEntryPointModel.getDisabledCategoriesType (line 48)
- RETURN in ReservesEntryPointModel.getExpiringReserveWillExpireSoon (line 51)
- ATTRIBUTE_ASSIGNMENT in ReservesEntryPointModel._initialize (line 64)

## Name references

- super in ReservesEntryPointModel.__init__ (line 10)
- ReservesEntryPointModel in ReservesEntryPointModel.__init__ (line 10)
- self in ReservesEntryPointModel.__init__ (line 10)
- properties in ReservesEntryPointModel.__init__ (line 10)
- commands in ReservesEntryPointModel.__init__ (line 10)
- self in ReservesEntryPointModel.getReserves (line 13)
- self in ReservesEntryPointModel.setReserves (line 16)
- value in ReservesEntryPointModel.setReserves (line 16)
- BoosterModel in ReservesEntryPointModel.getReservesType (line 20)
- self in ReservesEntryPointModel.getTotalReserves (line 23)
- self in ReservesEntryPointModel.setTotalReserves (line 26)
- value in ReservesEntryPointModel.setTotalReserves (line 26)
- self in ReservesEntryPointModel.getTotalLimitedReserves (line 29)
- self in ReservesEntryPointModel.setTotalLimitedReserves (line 32)
- value in ReservesEntryPointModel.setTotalLimitedReserves (line 32)
- self in ReservesEntryPointModel.getIsClanMember (line 35)
- self in ReservesEntryPointModel.setIsClanMember (line 38)
- value in ReservesEntryPointModel.setIsClanMember (line 38)
- self in ReservesEntryPointModel.getDisabledCategories (line 41)
- self in ReservesEntryPointModel.setDisabledCategories (line 44)
- value in ReservesEntryPointModel.setDisabledCategories (line 44)
- DisabledCategory in ReservesEntryPointModel.getDisabledCategoriesType (line 48)
- self in ReservesEntryPointModel.getExpiringReserveWillExpireSoon (line 51)
- self in ReservesEntryPointModel.setExpiringReserveWillExpireSoon (line 54)
- value in ReservesEntryPointModel.setExpiringReserveWillExpireSoon (line 54)
- super in ReservesEntryPointModel._initialize (line 57)
- ReservesEntryPointModel in ReservesEntryPointModel._initialize (line 57)
- self in ReservesEntryPointModel._initialize (line 57)
- self in ReservesEntryPointModel._initialize (line 58)
- Array in ReservesEntryPointModel._initialize (line 58)
- self in ReservesEntryPointModel._initialize (line 59)
- self in ReservesEntryPointModel._initialize (line 60)
- self in ReservesEntryPointModel._initialize (line 61)
- False in ReservesEntryPointModel._initialize (line 61)
- self in ReservesEntryPointModel._initialize (line 62)
- Array in ReservesEntryPointModel._initialize (line 62)
- self in ReservesEntryPointModel._initialize (line 63)
- False in ReservesEntryPointModel._initialize (line 63)
- self in ReservesEntryPointModel._initialize (line 64)
- self in ReservesEntryPointModel._initialize (line 64)
