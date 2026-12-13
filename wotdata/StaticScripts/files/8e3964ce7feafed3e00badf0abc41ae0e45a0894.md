# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_info_model.py
- Source type: loose
- Package: 
- SHA-1: 7222ec05a62909e44ee8de06f29f824cda87f8cd
- Status: **SOURCE_PARSED**
- Module: box_info_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BoxInfoModel — class (line 4)
  - Bases: ViewModel
- BoxInfoModel.__slots__ — assignment (line 5)
- BoxInfoModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- BoxInfoModel.getBoxCategory — method (line 10)
  - Arguments: self
- BoxInfoModel.setBoxCategory — method (line 13)
  - Arguments: self; value
- BoxInfoModel.getBoxesCount — method (line 16)
  - Arguments: self
- BoxInfoModel.setBoxesCount — method (line 19)
  - Arguments: self; value
- BoxInfoModel.getBoxesCountToGuaranteed — method (line 22)
  - Arguments: self
- BoxInfoModel.setBoxesCountToGuaranteed — method (line 25)
  - Arguments: self; value
- BoxInfoModel._initialize — method (line 28)
  - Arguments: self

## Imports and inheritance

- box_info_model -> frameworks.wulf (IMPORTS, line 2)
- box_info_model.BoxInfoModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- BoxInfoModel.__init__ -> super().__init__ (line 8)
- BoxInfoModel.__init__ -> super (line 8)
- BoxInfoModel.getBoxCategory -> self._getString (line 11)
- BoxInfoModel.setBoxCategory -> self._setString (line 14)
- BoxInfoModel.getBoxesCount -> self._getNumber (line 17)
- BoxInfoModel.setBoxesCount -> self._setNumber (line 20)
- BoxInfoModel.getBoxesCountToGuaranteed -> self._getNumber (line 23)
- BoxInfoModel.setBoxesCountToGuaranteed -> self._setNumber (line 26)
- BoxInfoModel._initialize -> super()._initialize (line 29)
- BoxInfoModel._initialize -> super (line 29)
- BoxInfoModel._initialize -> self._addStringProperty (line 30)
- BoxInfoModel._initialize -> self._addNumberProperty (line 31)
- BoxInfoModel._initialize -> self._addNumberProperty (line 32)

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

- RETURN in BoxInfoModel.getBoxCategory (line 11)
- RETURN in BoxInfoModel.getBoxesCount (line 17)
- RETURN in BoxInfoModel.getBoxesCountToGuaranteed (line 23)

## Name references

- super in BoxInfoModel.__init__ (line 8)
- BoxInfoModel in BoxInfoModel.__init__ (line 8)
- self in BoxInfoModel.__init__ (line 8)
- properties in BoxInfoModel.__init__ (line 8)
- commands in BoxInfoModel.__init__ (line 8)
- self in BoxInfoModel.getBoxCategory (line 11)
- self in BoxInfoModel.setBoxCategory (line 14)
- value in BoxInfoModel.setBoxCategory (line 14)
- self in BoxInfoModel.getBoxesCount (line 17)
- self in BoxInfoModel.setBoxesCount (line 20)
- value in BoxInfoModel.setBoxesCount (line 20)
- self in BoxInfoModel.getBoxesCountToGuaranteed (line 23)
- self in BoxInfoModel.setBoxesCountToGuaranteed (line 26)
- value in BoxInfoModel.setBoxesCountToGuaranteed (line 26)
- super in BoxInfoModel._initialize (line 29)
- BoxInfoModel in BoxInfoModel._initialize (line 29)
- self in BoxInfoModel._initialize (line 29)
- self in BoxInfoModel._initialize (line 30)
- self in BoxInfoModel._initialize (line 31)
- self in BoxInfoModel._initialize (line 32)
