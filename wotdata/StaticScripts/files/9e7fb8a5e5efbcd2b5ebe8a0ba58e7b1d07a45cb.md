# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/confirmation_model.py
- Source type: loose
- Package: 
- SHA-1: 776e3dbceb16a6001b2380acf170b1f2619762ba
- Status: **SOURCE_PARSED**
- Module: confirmation_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ConfirmationModel — class (line 5)
  - Bases: ViewModel
- ConfirmationModel.__slots__ — assignment (line 6)
- ConfirmationModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=2)
- ConfirmationModel.price — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ConfirmationModel.getPriceType — staticmethod (line 15)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ConfirmationModel.getEventName — method (line 19)
  - Arguments: self
- ConfirmationModel.setEventName — method (line 22)
  - Arguments: self; value
- ConfirmationModel._initialize — method (line 25)
  - Arguments: self

## Imports and inheritance

- confirmation_model -> frameworks.wulf (IMPORTS, line 2)
- confirmation_model -> gui.impl.gen.view_models.common.price_item_model (IMPORTS, line 3)
- confirmation_model.ConfirmationModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- ConfirmationModel.__init__ -> super().__init__ (line 9)
- ConfirmationModel.__init__ -> super (line 9)
- ConfirmationModel.price -> self._getViewModel (line 13)
- ConfirmationModel.getEventName -> self._getString (line 20)
- ConfirmationModel.setEventName -> self._setString (line 23)
- ConfirmationModel._initialize -> super()._initialize (line 26)
- ConfirmationModel._initialize -> super (line 26)
- ConfirmationModel._initialize -> self._addViewModelProperty (line 27)
- ConfirmationModel._initialize -> PriceItemModel (line 27)
- ConfirmationModel._initialize -> self._addStringProperty (line 28)
- ConfirmationModel._initialize -> self._addCommand (line 29)
- ConfirmationModel._initialize -> self._addCommand (line 30)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getViewModel [LOAD] (line 13)
- self._getString [LOAD] (line 20)
- self._setString [LOAD] (line 23)
- super()._initialize [LOAD] (line 26)
- self._addViewModelProperty [LOAD] (line 27)
- self._addStringProperty [LOAD] (line 28)
- self.confirm [STORE] (line 29)
- self._addCommand [LOAD] (line 29)
- self.cancel [STORE] (line 30)
- self._addCommand [LOAD] (line 30)

## Control flow and exception handling

- RETURN in ConfirmationModel.price (line 13)
- RETURN in ConfirmationModel.getPriceType (line 17)
- RETURN in ConfirmationModel.getEventName (line 20)
- ATTRIBUTE_ASSIGNMENT in ConfirmationModel._initialize (line 29)
- ATTRIBUTE_ASSIGNMENT in ConfirmationModel._initialize (line 30)

## Name references

- super in ConfirmationModel.__init__ (line 9)
- ConfirmationModel in ConfirmationModel.__init__ (line 9)
- self in ConfirmationModel.__init__ (line 9)
- properties in ConfirmationModel.__init__ (line 9)
- commands in ConfirmationModel.__init__ (line 9)
- self in ConfirmationModel.price (line 13)
- PriceItemModel in ConfirmationModel.getPriceType (line 17)
- self in ConfirmationModel.getEventName (line 20)
- self in ConfirmationModel.setEventName (line 23)
- value in ConfirmationModel.setEventName (line 23)
- super in ConfirmationModel._initialize (line 26)
- ConfirmationModel in ConfirmationModel._initialize (line 26)
- self in ConfirmationModel._initialize (line 26)
- self in ConfirmationModel._initialize (line 27)
- PriceItemModel in ConfirmationModel._initialize (line 27)
- self in ConfirmationModel._initialize (line 28)
- self in ConfirmationModel._initialize (line 29)
- self in ConfirmationModel._initialize (line 29)
- self in ConfirmationModel._initialize (line 30)
- self in ConfirmationModel._initialize (line 30)
