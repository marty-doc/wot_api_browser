# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/toys_list_model.py
- Source type: loose
- Package: 
- SHA-1: 9c49d9b2c80f8abc3c28635ae5325651dd62663f
- Status: **SOURCE_PARSED**
- Module: toys_list_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ToysListModel — class (line 5)
  - Bases: ViewModel
- ToysListModel.__slots__ — assignment (line 6)
- ToysListModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=3)
- ToysListModel.getToys — method (line 11)
  - Arguments: self
- ToysListModel.setToys — method (line 14)
  - Arguments: self; value
- ToysListModel.getToysType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ToysListModel.getType — method (line 21)
  - Arguments: self
- ToysListModel.setType — method (line 24)
  - Arguments: self; value
- ToysListModel._initialize — method (line 27)
  - Arguments: self

## Imports and inheritance

- toys_list_model -> frameworks.wulf (IMPORTS, line 2)
- toys_list_model -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.toy_model (IMPORTS, line 3)
- toys_list_model.ToysListModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- ToysListModel.__init__ -> super().__init__ (line 9)
- ToysListModel.__init__ -> super (line 9)
- ToysListModel.getToys -> self._getArray (line 12)
- ToysListModel.setToys -> self._setArray (line 15)
- ToysListModel.getType -> self._getString (line 22)
- ToysListModel.setType -> self._setString (line 25)
- ToysListModel._initialize -> super()._initialize (line 28)
- ToysListModel._initialize -> super (line 28)
- ToysListModel._initialize -> self._addArrayProperty (line 29)
- ToysListModel._initialize -> Array (line 29)
- ToysListModel._initialize -> self._addStringProperty (line 30)
- ToysListModel._initialize -> self._addCommand (line 31)
- ToysListModel._initialize -> self._addCommand (line 32)
- ToysListModel._initialize -> self._addCommand (line 33)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getArray [LOAD] (line 12)
- self._setArray [LOAD] (line 15)
- self._getString [LOAD] (line 22)
- self._setString [LOAD] (line 25)
- super()._initialize [LOAD] (line 28)
- self._addArrayProperty [LOAD] (line 29)
- self._addStringProperty [LOAD] (line 30)
- self.onApplySelection [STORE] (line 31)
- self._addCommand [LOAD] (line 31)
- self.onListClose [STORE] (line 32)
- self._addCommand [LOAD] (line 32)
- self.onAllToysSeen [STORE] (line 33)
- self._addCommand [LOAD] (line 33)

## Control flow and exception handling

- RETURN in ToysListModel.getToys (line 12)
- RETURN in ToysListModel.getToysType (line 19)
- RETURN in ToysListModel.getType (line 22)
- ATTRIBUTE_ASSIGNMENT in ToysListModel._initialize (line 31)
- ATTRIBUTE_ASSIGNMENT in ToysListModel._initialize (line 32)
- ATTRIBUTE_ASSIGNMENT in ToysListModel._initialize (line 33)

## Name references

- super in ToysListModel.__init__ (line 9)
- ToysListModel in ToysListModel.__init__ (line 9)
- self in ToysListModel.__init__ (line 9)
- properties in ToysListModel.__init__ (line 9)
- commands in ToysListModel.__init__ (line 9)
- self in ToysListModel.getToys (line 12)
- self in ToysListModel.setToys (line 15)
- value in ToysListModel.setToys (line 15)
- ToyModel in ToysListModel.getToysType (line 19)
- self in ToysListModel.getType (line 22)
- self in ToysListModel.setType (line 25)
- value in ToysListModel.setType (line 25)
- super in ToysListModel._initialize (line 28)
- ToysListModel in ToysListModel._initialize (line 28)
- self in ToysListModel._initialize (line 28)
- self in ToysListModel._initialize (line 29)
- Array in ToysListModel._initialize (line 29)
- self in ToysListModel._initialize (line 30)
- self in ToysListModel._initialize (line 31)
- self in ToysListModel._initialize (line 31)
- self in ToysListModel._initialize (line 32)
- self in ToysListModel._initialize (line 32)
- self in ToysListModel._initialize (line 33)
- self in ToysListModel._initialize (line 33)
