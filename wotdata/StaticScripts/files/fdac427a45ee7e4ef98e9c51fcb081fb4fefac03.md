# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/common/bonuses_model.py
- Source type: loose
- Package: 
- SHA-1: e8b2b0369a10ae8ea48b7c4ddcc3dfce7eefdca7
- Status: **SOURCE_PARSED**
- Module: bonuses_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BonusesModel — class (line 5)
  - Bases: ViewModel
- BonusesModel.__slots__ — assignment (line 6)
- BonusesModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- BonusesModel.getItems — method (line 11)
  - Arguments: self
- BonusesModel.setItems — method (line 14)
  - Arguments: self; value
- BonusesModel.getItemsType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- BonusesModel.getTitle — method (line 21)
  - Arguments: self
- BonusesModel.setTitle — method (line 24)
  - Arguments: self; value
- BonusesModel._initialize — method (line 27)
  - Arguments: self

## Imports and inheritance

- bonuses_model -> frameworks.wulf (IMPORTS, line 2)
- bonuses_model -> gui.impl.gen.view_models.common.bonus_model (IMPORTS, line 3)
- bonuses_model.BonusesModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- BonusesModel.__init__ -> super().__init__ (line 9)
- BonusesModel.__init__ -> super (line 9)
- BonusesModel.getItems -> self._getArray (line 12)
- BonusesModel.setItems -> self._setArray (line 15)
- BonusesModel.getTitle -> self._getString (line 22)
- BonusesModel.setTitle -> self._setString (line 25)
- BonusesModel._initialize -> super()._initialize (line 28)
- BonusesModel._initialize -> super (line 28)
- BonusesModel._initialize -> self._addArrayProperty (line 29)
- BonusesModel._initialize -> Array (line 29)
- BonusesModel._initialize -> self._addStringProperty (line 30)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getArray [LOAD] (line 12)
- self._setArray [LOAD] (line 15)
- self._getString [LOAD] (line 22)
- self._setString [LOAD] (line 25)
- super()._initialize [LOAD] (line 28)
- self._addArrayProperty [LOAD] (line 29)
- self._addStringProperty [LOAD] (line 30)

## Control flow and exception handling

- RETURN in BonusesModel.getItems (line 12)
- RETURN in BonusesModel.getItemsType (line 19)
- RETURN in BonusesModel.getTitle (line 22)

## Name references

- super in BonusesModel.__init__ (line 9)
- BonusesModel in BonusesModel.__init__ (line 9)
- self in BonusesModel.__init__ (line 9)
- properties in BonusesModel.__init__ (line 9)
- commands in BonusesModel.__init__ (line 9)
- self in BonusesModel.getItems (line 12)
- self in BonusesModel.setItems (line 15)
- value in BonusesModel.setItems (line 15)
- BonusModel in BonusesModel.getItemsType (line 19)
- self in BonusesModel.getTitle (line 22)
- self in BonusesModel.setTitle (line 25)
- value in BonusesModel.setTitle (line 25)
- super in BonusesModel._initialize (line 28)
- BonusesModel in BonusesModel._initialize (line 28)
- self in BonusesModel._initialize (line 28)
- self in BonusesModel._initialize (line 29)
- Array in BonusesModel._initialize (line 29)
- self in BonusesModel._initialize (line 30)
