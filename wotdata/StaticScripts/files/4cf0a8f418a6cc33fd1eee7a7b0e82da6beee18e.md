# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py
- Source type: loose
- Package: 
- SHA-1: 50e5f9ad27b7b870759afc9589ff0b111fb58f08
- Status: **SOURCE_PARSED**
- Module: consumables_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ConsumablesModel — class (line 6)
  - Bases: BaseLoadoutModel
- ConsumablesModel.__slots__ — assignment (line 7)
- ConsumablesModel.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=4); Num(n=1)
- ConsumablesModel.getHasChanges — method (line 12)
  - Arguments: self
- ConsumablesModel.setHasChanges — method (line 15)
  - Arguments: self; value
- ConsumablesModel.getAutoloadEnabled — method (line 18)
  - Arguments: self
- ConsumablesModel.setAutoloadEnabled — method (line 21)
  - Arguments: self; value
- ConsumablesModel.getConsumables — method (line 24)
  - Arguments: self
- ConsumablesModel.setConsumables — method (line 27)
  - Arguments: self; value
- ConsumablesModel.getConsumablesType — staticmethod (line 30)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ConsumablesModel._initialize — method (line 34)
  - Arguments: self

## Imports and inheritance

- consumables_model -> frameworks.wulf (IMPORTS, line 2)
- consumables_model -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model (IMPORTS, line 3)
- consumables_model -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.consumable_slot_model (IMPORTS, line 4)
- consumables_model.ConsumablesModel -> BaseLoadoutModel (INHERITS, line 6)

## Function and method calls

- ConsumablesModel.__init__ -> super().__init__ (line 10)
- ConsumablesModel.__init__ -> super (line 10)
- ConsumablesModel.getHasChanges -> self._getBool (line 13)
- ConsumablesModel.setHasChanges -> self._setBool (line 16)
- ConsumablesModel.getAutoloadEnabled -> self._getBool (line 19)
- ConsumablesModel.setAutoloadEnabled -> self._setBool (line 22)
- ConsumablesModel.getConsumables -> self._getArray (line 25)
- ConsumablesModel.setConsumables -> self._setArray (line 28)
- ConsumablesModel._initialize -> super()._initialize (line 35)
- ConsumablesModel._initialize -> super (line 35)
- ConsumablesModel._initialize -> self._addBoolProperty (line 36)
- ConsumablesModel._initialize -> self._addBoolProperty (line 37)
- ConsumablesModel._initialize -> self._addArrayProperty (line 38)
- ConsumablesModel._initialize -> Array (line 38)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getBool [LOAD] (line 13)
- self._setBool [LOAD] (line 16)
- self._getBool [LOAD] (line 19)
- self._setBool [LOAD] (line 22)
- self._getArray [LOAD] (line 25)
- self._setArray [LOAD] (line 28)
- super()._initialize [LOAD] (line 35)
- self._addBoolProperty [LOAD] (line 36)
- self._addBoolProperty [LOAD] (line 37)
- self._addArrayProperty [LOAD] (line 38)

## Control flow and exception handling

- RETURN in ConsumablesModel.getHasChanges (line 13)
- RETURN in ConsumablesModel.getAutoloadEnabled (line 19)
- RETURN in ConsumablesModel.getConsumables (line 25)
- RETURN in ConsumablesModel.getConsumablesType (line 32)

## Name references

- super in ConsumablesModel.__init__ (line 10)
- ConsumablesModel in ConsumablesModel.__init__ (line 10)
- self in ConsumablesModel.__init__ (line 10)
- properties in ConsumablesModel.__init__ (line 10)
- commands in ConsumablesModel.__init__ (line 10)
- self in ConsumablesModel.getHasChanges (line 13)
- self in ConsumablesModel.setHasChanges (line 16)
- value in ConsumablesModel.setHasChanges (line 16)
- self in ConsumablesModel.getAutoloadEnabled (line 19)
- self in ConsumablesModel.setAutoloadEnabled (line 22)
- value in ConsumablesModel.setAutoloadEnabled (line 22)
- self in ConsumablesModel.getConsumables (line 25)
- self in ConsumablesModel.setConsumables (line 28)
- value in ConsumablesModel.setConsumables (line 28)
- ConsumableSlotModel in ConsumablesModel.getConsumablesType (line 32)
- super in ConsumablesModel._initialize (line 35)
- ConsumablesModel in ConsumablesModel._initialize (line 35)
- self in ConsumablesModel._initialize (line 35)
- self in ConsumablesModel._initialize (line 36)
- False in ConsumablesModel._initialize (line 36)
- self in ConsumablesModel._initialize (line 37)
- False in ConsumablesModel._initialize (line 37)
- self in ConsumablesModel._initialize (line 38)
- Array in ConsumablesModel._initialize (line 38)
