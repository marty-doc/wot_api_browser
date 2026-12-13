# Static script analysis

- Source: scripts/client/comp7/gui/impl/gen/view_models/views/lobby/division_info_model.py
- Source type: loose
- Package: 
- SHA-1: 1bf1397477504927ff849a7e0821223dc92dc3fa
- Status: **SOURCE_PARSED**
- Module: division_info_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DivisionInfoModel — class (line 5)
  - Bases: ViewModel
- DivisionInfoModel.__slots__ — assignment (line 6)
- DivisionInfoModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- DivisionInfoModel.getName — method (line 11)
  - Arguments: self
- DivisionInfoModel.setName — method (line 14)
  - Arguments: self; value
- DivisionInfoModel.getFrom — method (line 17)
  - Arguments: self
- DivisionInfoModel.setFrom — method (line 20)
  - Arguments: self; value
- DivisionInfoModel.getTo — method (line 23)
  - Arguments: self
- DivisionInfoModel.setTo — method (line 26)
  - Arguments: self; value
- DivisionInfoModel._initialize — method (line 29)
  - Arguments: self

## Imports and inheritance

- division_info_model -> comp7.gui.impl.gen.view_models.views.lobby.enums (IMPORTS, line 2)
- division_info_model -> frameworks.wulf (IMPORTS, line 3)
- division_info_model.DivisionInfoModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- DivisionInfoModel.__init__ -> super().__init__ (line 9)
- DivisionInfoModel.__init__ -> super (line 9)
- DivisionInfoModel.getName -> Division (line 12)
- DivisionInfoModel.getName -> self._getNumber (line 12)
- DivisionInfoModel.setName -> self._setNumber (line 15)
- DivisionInfoModel.getFrom -> self._getNumber (line 18)
- DivisionInfoModel.setFrom -> self._setNumber (line 21)
- DivisionInfoModel.getTo -> self._getNumber (line 24)
- DivisionInfoModel.setTo -> self._setNumber (line 27)
- DivisionInfoModel._initialize -> super()._initialize (line 30)
- DivisionInfoModel._initialize -> super (line 30)
- DivisionInfoModel._initialize -> self._addNumberProperty (line 31)
- DivisionInfoModel._initialize -> self._addNumberProperty (line 32)
- DivisionInfoModel._initialize -> self._addNumberProperty (line 33)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getNumber [LOAD] (line 12)
- self._setNumber [LOAD] (line 15)
- value.value [LOAD] (line 15)
- self._getNumber [LOAD] (line 18)
- self._setNumber [LOAD] (line 21)
- self._getNumber [LOAD] (line 24)
- self._setNumber [LOAD] (line 27)
- super()._initialize [LOAD] (line 30)
- self._addNumberProperty [LOAD] (line 31)
- self._addNumberProperty [LOAD] (line 32)
- self._addNumberProperty [LOAD] (line 33)

## Control flow and exception handling

- RETURN in DivisionInfoModel.getName (line 12)
- RETURN in DivisionInfoModel.getFrom (line 18)
- RETURN in DivisionInfoModel.getTo (line 24)

## Name references

- super in DivisionInfoModel.__init__ (line 9)
- DivisionInfoModel in DivisionInfoModel.__init__ (line 9)
- self in DivisionInfoModel.__init__ (line 9)
- properties in DivisionInfoModel.__init__ (line 9)
- commands in DivisionInfoModel.__init__ (line 9)
- Division in DivisionInfoModel.getName (line 12)
- self in DivisionInfoModel.getName (line 12)
- self in DivisionInfoModel.setName (line 15)
- value in DivisionInfoModel.setName (line 15)
- self in DivisionInfoModel.getFrom (line 18)
- self in DivisionInfoModel.setFrom (line 21)
- value in DivisionInfoModel.setFrom (line 21)
- self in DivisionInfoModel.getTo (line 24)
- self in DivisionInfoModel.setTo (line 27)
- value in DivisionInfoModel.setTo (line 27)
- super in DivisionInfoModel._initialize (line 30)
- DivisionInfoModel in DivisionInfoModel._initialize (line 30)
- self in DivisionInfoModel._initialize (line 30)
- self in DivisionInfoModel._initialize (line 31)
- self in DivisionInfoModel._initialize (line 32)
- self in DivisionInfoModel._initialize (line 33)
