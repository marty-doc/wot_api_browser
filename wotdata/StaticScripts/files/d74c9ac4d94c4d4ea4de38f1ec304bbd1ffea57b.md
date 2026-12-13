# Static script analysis

- Source: scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/progression_base_model.py
- Source type: loose
- Package: 
- SHA-1: f6fd021c5d1ab17c902c0eb0018ae8e70f07b956
- Status: **SOURCE_PARSED**
- Module: progression_base_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ProgressionBaseModel — class (line 4)
  - Bases: ViewModel
- ProgressionBaseModel.__slots__ — assignment (line 5)
- ProgressionBaseModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- ProgressionBaseModel.getCurrentItemIndex — method (line 10)
  - Arguments: self
- ProgressionBaseModel.setCurrentItemIndex — method (line 13)
  - Arguments: self; value
- ProgressionBaseModel.getTopPercentage — method (line 16)
  - Arguments: self
- ProgressionBaseModel.setTopPercentage — method (line 19)
  - Arguments: self; value
- ProgressionBaseModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- progression_base_model -> frameworks.wulf (IMPORTS, line 2)
- progression_base_model.ProgressionBaseModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- ProgressionBaseModel.__init__ -> super().__init__ (line 8)
- ProgressionBaseModel.__init__ -> super (line 8)
- ProgressionBaseModel.getCurrentItemIndex -> self._getNumber (line 11)
- ProgressionBaseModel.setCurrentItemIndex -> self._setNumber (line 14)
- ProgressionBaseModel.getTopPercentage -> self._getNumber (line 17)
- ProgressionBaseModel.setTopPercentage -> self._setNumber (line 20)
- ProgressionBaseModel._initialize -> super()._initialize (line 23)
- ProgressionBaseModel._initialize -> super (line 23)
- ProgressionBaseModel._initialize -> self._addNumberProperty (line 24)
- ProgressionBaseModel._initialize -> self._addNumberProperty (line 25)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getNumber [LOAD] (line 17)
- self._setNumber [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addNumberProperty [LOAD] (line 24)
- self._addNumberProperty [LOAD] (line 25)

## Control flow and exception handling

- RETURN in ProgressionBaseModel.getCurrentItemIndex (line 11)
- RETURN in ProgressionBaseModel.getTopPercentage (line 17)

## Name references

- super in ProgressionBaseModel.__init__ (line 8)
- ProgressionBaseModel in ProgressionBaseModel.__init__ (line 8)
- self in ProgressionBaseModel.__init__ (line 8)
- properties in ProgressionBaseModel.__init__ (line 8)
- commands in ProgressionBaseModel.__init__ (line 8)
- self in ProgressionBaseModel.getCurrentItemIndex (line 11)
- self in ProgressionBaseModel.setCurrentItemIndex (line 14)
- value in ProgressionBaseModel.setCurrentItemIndex (line 14)
- self in ProgressionBaseModel.getTopPercentage (line 17)
- self in ProgressionBaseModel.setTopPercentage (line 20)
- value in ProgressionBaseModel.setTopPercentage (line 20)
- super in ProgressionBaseModel._initialize (line 23)
- ProgressionBaseModel in ProgressionBaseModel._initialize (line 23)
- self in ProgressionBaseModel._initialize (line 23)
- self in ProgressionBaseModel._initialize (line 24)
- self in ProgressionBaseModel._initialize (line 25)
