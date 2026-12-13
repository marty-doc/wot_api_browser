# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/common/tutorial/descriptions_model.py
- Source type: loose
- Package: 
- SHA-1: b440e588afcf9dabac540790d9930a852e1653cc
- Status: **SOURCE_PARSED**
- Module: descriptions_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DescriptionsModel — class (line 5)
  - Bases: ViewModel
- DescriptionsModel.__slots__ — assignment (line 6)
- DescriptionsModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- DescriptionsModel.getViews — method (line 11)
  - Arguments: self
- DescriptionsModel.setViews — method (line 14)
  - Arguments: self; value
- DescriptionsModel.getViewsType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- DescriptionsModel._initialize — method (line 21)
  - Arguments: self

## Imports and inheritance

- descriptions_model -> frameworks.wulf (IMPORTS, line 2)
- descriptions_model -> gui.impl.gen.view_models.common.tutorial.view_description_model (IMPORTS, line 3)
- descriptions_model.DescriptionsModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- DescriptionsModel.__init__ -> super().__init__ (line 9)
- DescriptionsModel.__init__ -> super (line 9)
- DescriptionsModel.getViews -> self._getArray (line 12)
- DescriptionsModel.setViews -> self._setArray (line 15)
- DescriptionsModel._initialize -> super()._initialize (line 22)
- DescriptionsModel._initialize -> super (line 22)
- DescriptionsModel._initialize -> self._addArrayProperty (line 23)
- DescriptionsModel._initialize -> Array (line 23)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getArray [LOAD] (line 12)
- self._setArray [LOAD] (line 15)
- super()._initialize [LOAD] (line 22)
- self._addArrayProperty [LOAD] (line 23)

## Control flow and exception handling

- RETURN in DescriptionsModel.getViews (line 12)
- RETURN in DescriptionsModel.getViewsType (line 19)

## Name references

- super in DescriptionsModel.__init__ (line 9)
- DescriptionsModel in DescriptionsModel.__init__ (line 9)
- self in DescriptionsModel.__init__ (line 9)
- properties in DescriptionsModel.__init__ (line 9)
- commands in DescriptionsModel.__init__ (line 9)
- self in DescriptionsModel.getViews (line 12)
- self in DescriptionsModel.setViews (line 15)
- value in DescriptionsModel.setViews (line 15)
- ViewDescriptionModel in DescriptionsModel.getViewsType (line 19)
- super in DescriptionsModel._initialize (line 22)
- DescriptionsModel in DescriptionsModel._initialize (line 22)
- self in DescriptionsModel._initialize (line 22)
- self in DescriptionsModel._initialize (line 23)
- Array in DescriptionsModel._initialize (line 23)
