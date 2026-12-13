# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/customization/customization_cart/cart_season_model.py
- Source type: loose
- Package: 
- SHA-1: 9eef3be88e5196fabfc7a26239738d8f23c31530
- Status: **SOURCE_PARSED**
- Module: cart_season_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CartSeasonModel — class (line 6)
  - Bases: ViewModel
- CartSeasonModel.__slots__ — assignment (line 7)
- CartSeasonModel.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- CartSeasonModel.items — property (line 12)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- CartSeasonModel.getItemsType — staticmethod (line 16)
  - Decorators: Name(id='staticmethod', ctx=Load())
- CartSeasonModel.getName — method (line 20)
  - Arguments: self
- CartSeasonModel.setName — method (line 23)
  - Arguments: self; value
- CartSeasonModel.getCount — method (line 26)
  - Arguments: self
- CartSeasonModel.setCount — method (line 29)
  - Arguments: self; value
- CartSeasonModel.getBonusType — method (line 32)
  - Arguments: self
- CartSeasonModel.setBonusType — method (line 35)
  - Arguments: self; value
- CartSeasonModel.getBonusValue — method (line 38)
  - Arguments: self
- CartSeasonModel.setBonusValue — method (line 41)
  - Arguments: self; value
- CartSeasonModel._initialize — method (line 44)
  - Arguments: self

## Imports and inheritance

- cart_season_model -> frameworks.wulf (IMPORTS, line 2)
- cart_season_model -> gui.impl.wrappers.user_list_model (IMPORTS, line 3)
- cart_season_model -> gui.impl.gen.view_models.views.lobby.customization.customization_cart.cart_slot_model (IMPORTS, line 4)
- cart_season_model.CartSeasonModel -> ViewModel (INHERITS, line 6)

## Function and method calls

- CartSeasonModel.__init__ -> super().__init__ (line 10)
- CartSeasonModel.__init__ -> super (line 10)
- CartSeasonModel.items -> self._getViewModel (line 14)
- CartSeasonModel.getName -> self._getString (line 21)
- CartSeasonModel.setName -> self._setString (line 24)
- CartSeasonModel.getCount -> self._getNumber (line 27)
- CartSeasonModel.setCount -> self._setNumber (line 30)
- CartSeasonModel.getBonusType -> self._getString (line 33)
- CartSeasonModel.setBonusType -> self._setString (line 36)
- CartSeasonModel.getBonusValue -> self._getString (line 39)
- CartSeasonModel.setBonusValue -> self._setString (line 42)
- CartSeasonModel._initialize -> super()._initialize (line 45)
- CartSeasonModel._initialize -> super (line 45)
- CartSeasonModel._initialize -> self._addViewModelProperty (line 46)
- CartSeasonModel._initialize -> UserListModel (line 46)
- CartSeasonModel._initialize -> self._addStringProperty (line 47)
- CartSeasonModel._initialize -> self._addNumberProperty (line 48)
- CartSeasonModel._initialize -> self._addStringProperty (line 49)
- CartSeasonModel._initialize -> self._addStringProperty (line 50)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getViewModel [LOAD] (line 14)
- self._getString [LOAD] (line 21)
- self._setString [LOAD] (line 24)
- self._getNumber [LOAD] (line 27)
- self._setNumber [LOAD] (line 30)
- self._getString [LOAD] (line 33)
- self._setString [LOAD] (line 36)
- self._getString [LOAD] (line 39)
- self._setString [LOAD] (line 42)
- super()._initialize [LOAD] (line 45)
- self._addViewModelProperty [LOAD] (line 46)
- self._addStringProperty [LOAD] (line 47)
- self._addNumberProperty [LOAD] (line 48)
- self._addStringProperty [LOAD] (line 49)
- self._addStringProperty [LOAD] (line 50)

## Control flow and exception handling

- RETURN in CartSeasonModel.items (line 14)
- RETURN in CartSeasonModel.getItemsType (line 18)
- RETURN in CartSeasonModel.getName (line 21)
- RETURN in CartSeasonModel.getCount (line 27)
- RETURN in CartSeasonModel.getBonusType (line 33)
- RETURN in CartSeasonModel.getBonusValue (line 39)

## Name references

- super in CartSeasonModel.__init__ (line 10)
- CartSeasonModel in CartSeasonModel.__init__ (line 10)
- self in CartSeasonModel.__init__ (line 10)
- properties in CartSeasonModel.__init__ (line 10)
- commands in CartSeasonModel.__init__ (line 10)
- self in CartSeasonModel.items (line 14)
- CartSlotModel in CartSeasonModel.getItemsType (line 18)
- self in CartSeasonModel.getName (line 21)
- self in CartSeasonModel.setName (line 24)
- value in CartSeasonModel.setName (line 24)
- self in CartSeasonModel.getCount (line 27)
- self in CartSeasonModel.setCount (line 30)
- value in CartSeasonModel.setCount (line 30)
- self in CartSeasonModel.getBonusType (line 33)
- self in CartSeasonModel.setBonusType (line 36)
- value in CartSeasonModel.setBonusType (line 36)
- self in CartSeasonModel.getBonusValue (line 39)
- self in CartSeasonModel.setBonusValue (line 42)
- value in CartSeasonModel.setBonusValue (line 42)
- super in CartSeasonModel._initialize (line 45)
- CartSeasonModel in CartSeasonModel._initialize (line 45)
- self in CartSeasonModel._initialize (line 45)
- self in CartSeasonModel._initialize (line 46)
- UserListModel in CartSeasonModel._initialize (line 46)
- self in CartSeasonModel._initialize (line 47)
- self in CartSeasonModel._initialize (line 48)
- self in CartSeasonModel._initialize (line 49)
- self in CartSeasonModel._initialize (line 50)
