# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_rank_model.pyc
- Source type: loose
- Package: 
- SHA-1: 6f9f62c12dea94514ce0a4346b963008b639a3b0
- Status: **BYTECODE_DECOMPILED**
- Module: mode_selector_rank_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ModeSelectorRankModel — class (line 4)
  - Bases: ViewModel
- ModeSelectorRankModel.__slots__ — assignment (line 5)
- ModeSelectorRankModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=0)
- ModeSelectorRankModel.getDivisionID — method (line 10)
  - Arguments: self
- ModeSelectorRankModel.setDivisionID — method (line 13)
  - Arguments: self; value
- ModeSelectorRankModel.getRankID — method (line 16)
  - Arguments: self
- ModeSelectorRankModel.setRankID — method (line 19)
  - Arguments: self; value
- ModeSelectorRankModel.getRankName — method (line 22)
  - Arguments: self
- ModeSelectorRankModel.setRankName — method (line 25)
  - Arguments: self; value
- ModeSelectorRankModel.getIsQualification — method (line 28)
  - Arguments: self
- ModeSelectorRankModel.setIsQualification — method (line 31)
  - Arguments: self; value
- ModeSelectorRankModel.getIsUnburnable — method (line 34)
  - Arguments: self
- ModeSelectorRankModel.setIsUnburnable — method (line 37)
  - Arguments: self; value
- ModeSelectorRankModel.getShieldHP — method (line 40)
  - Arguments: self
- ModeSelectorRankModel.setShieldHP — method (line 43)
  - Arguments: self; value
- ModeSelectorRankModel._initialize — method (line 46)
  - Arguments: self

## Imports and inheritance

- mode_selector_rank_model -> frameworks.wulf (IMPORTS, line 2)
- mode_selector_rank_model.ModeSelectorRankModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- ModeSelectorRankModel.__init__ -> super().__init__ (line 8)
- ModeSelectorRankModel.__init__ -> super (line 8)
- ModeSelectorRankModel.getDivisionID -> self._getNumber (line 11)
- ModeSelectorRankModel.setDivisionID -> self._setNumber (line 14)
- ModeSelectorRankModel.getRankID -> self._getNumber (line 17)
- ModeSelectorRankModel.setRankID -> self._setNumber (line 20)
- ModeSelectorRankModel.getRankName -> self._getNumber (line 23)
- ModeSelectorRankModel.setRankName -> self._setNumber (line 26)
- ModeSelectorRankModel.getIsQualification -> self._getBool (line 29)
- ModeSelectorRankModel.setIsQualification -> self._setBool (line 32)
- ModeSelectorRankModel.getIsUnburnable -> self._getBool (line 35)
- ModeSelectorRankModel.setIsUnburnable -> self._setBool (line 38)
- ModeSelectorRankModel.getShieldHP -> self._getNumber (line 41)
- ModeSelectorRankModel.setShieldHP -> self._setNumber (line 44)
- ModeSelectorRankModel._initialize -> super()._initialize (line 47)
- ModeSelectorRankModel._initialize -> super (line 47)
- ModeSelectorRankModel._initialize -> self._addNumberProperty (line 48)
- ModeSelectorRankModel._initialize -> self._addNumberProperty (line 49)
- ModeSelectorRankModel._initialize -> self._addNumberProperty (line 50)
- ModeSelectorRankModel._initialize -> self._addBoolProperty (line 51)
- ModeSelectorRankModel._initialize -> self._addBoolProperty (line 52)
- ModeSelectorRankModel._initialize -> self._addNumberProperty (line 53)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getNumber [LOAD] (line 17)
- self._setNumber [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- self._getBool [LOAD] (line 29)
- self._setBool [LOAD] (line 32)
- self._getBool [LOAD] (line 35)
- self._setBool [LOAD] (line 38)
- self._getNumber [LOAD] (line 41)
- self._setNumber [LOAD] (line 44)
- super()._initialize [LOAD] (line 47)
- self._addNumberProperty [LOAD] (line 48)
- self._addNumberProperty [LOAD] (line 49)
- self._addNumberProperty [LOAD] (line 50)
- self._addBoolProperty [LOAD] (line 51)
- self._addBoolProperty [LOAD] (line 52)
- self._addNumberProperty [LOAD] (line 53)

## Control flow and exception handling

- RETURN in ModeSelectorRankModel.getDivisionID (line 11)
- RETURN in ModeSelectorRankModel.getRankID (line 17)
- RETURN in ModeSelectorRankModel.getRankName (line 23)
- RETURN in ModeSelectorRankModel.getIsQualification (line 29)
- RETURN in ModeSelectorRankModel.getIsUnburnable (line 35)
- RETURN in ModeSelectorRankModel.getShieldHP (line 41)

## Name references

- super in ModeSelectorRankModel.__init__ (line 8)
- ModeSelectorRankModel in ModeSelectorRankModel.__init__ (line 8)
- self in ModeSelectorRankModel.__init__ (line 8)
- properties in ModeSelectorRankModel.__init__ (line 8)
- commands in ModeSelectorRankModel.__init__ (line 8)
- self in ModeSelectorRankModel.getDivisionID (line 11)
- self in ModeSelectorRankModel.setDivisionID (line 14)
- value in ModeSelectorRankModel.setDivisionID (line 14)
- self in ModeSelectorRankModel.getRankID (line 17)
- self in ModeSelectorRankModel.setRankID (line 20)
- value in ModeSelectorRankModel.setRankID (line 20)
- self in ModeSelectorRankModel.getRankName (line 23)
- self in ModeSelectorRankModel.setRankName (line 26)
- value in ModeSelectorRankModel.setRankName (line 26)
- self in ModeSelectorRankModel.getIsQualification (line 29)
- self in ModeSelectorRankModel.setIsQualification (line 32)
- value in ModeSelectorRankModel.setIsQualification (line 32)
- self in ModeSelectorRankModel.getIsUnburnable (line 35)
- self in ModeSelectorRankModel.setIsUnburnable (line 38)
- value in ModeSelectorRankModel.setIsUnburnable (line 38)
- self in ModeSelectorRankModel.getShieldHP (line 41)
- self in ModeSelectorRankModel.setShieldHP (line 44)
- value in ModeSelectorRankModel.setShieldHP (line 44)
- super in ModeSelectorRankModel._initialize (line 47)
- ModeSelectorRankModel in ModeSelectorRankModel._initialize (line 47)
- self in ModeSelectorRankModel._initialize (line 47)
- self in ModeSelectorRankModel._initialize (line 48)
- self in ModeSelectorRankModel._initialize (line 49)
- self in ModeSelectorRankModel._initialize (line 50)
- self in ModeSelectorRankModel._initialize (line 51)
- False in ModeSelectorRankModel._initialize (line 51)
- self in ModeSelectorRankModel._initialize (line 52)
- False in ModeSelectorRankModel._initialize (line 52)
- self in ModeSelectorRankModel._initialize (line 53)
