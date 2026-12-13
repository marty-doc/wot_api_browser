# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/consumable_slot_model.py
- Source type: loose
- Package: 
- SHA-1: ba18555aac8d2d10a172ab0489f7d212cf7b6ad9
- Status: **SOURCE_PARSED**
- Module: consumable_slot_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ConsumableSlotModel — class (line 4)
  - Bases: BaseSlotModel
- ConsumableSlotModel.__slots__ — assignment (line 5)
- ConsumableSlotModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=25); Num(n=0)
- ConsumableSlotModel.getDescription — method (line 10)
  - Arguments: self
- ConsumableSlotModel.setDescription — method (line 13)
  - Arguments: self; value
- ConsumableSlotModel.getIsBuiltIn — method (line 16)
  - Arguments: self
- ConsumableSlotModel.setIsBuiltIn — method (line 19)
  - Arguments: self; value
- ConsumableSlotModel.getItemName — method (line 22)
  - Arguments: self
- ConsumableSlotModel.setItemName — method (line 25)
  - Arguments: self; value
- ConsumableSlotModel.getIsBuyMoreDisabled — method (line 28)
  - Arguments: self
- ConsumableSlotModel.setIsBuyMoreDisabled — method (line 31)
  - Arguments: self; value
- ConsumableSlotModel._initialize — method (line 34)
  - Arguments: self

## Imports and inheritance

- consumable_slot_model -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model (IMPORTS, line 2)
- consumable_slot_model.ConsumableSlotModel -> BaseSlotModel (INHERITS, line 4)

## Function and method calls

- ConsumableSlotModel.__init__ -> super().__init__ (line 8)
- ConsumableSlotModel.__init__ -> super (line 8)
- ConsumableSlotModel.getDescription -> self._getString (line 11)
- ConsumableSlotModel.setDescription -> self._setString (line 14)
- ConsumableSlotModel.getIsBuiltIn -> self._getBool (line 17)
- ConsumableSlotModel.setIsBuiltIn -> self._setBool (line 20)
- ConsumableSlotModel.getItemName -> self._getString (line 23)
- ConsumableSlotModel.setItemName -> self._setString (line 26)
- ConsumableSlotModel.getIsBuyMoreDisabled -> self._getBool (line 29)
- ConsumableSlotModel.setIsBuyMoreDisabled -> self._setBool (line 32)
- ConsumableSlotModel._initialize -> super()._initialize (line 35)
- ConsumableSlotModel._initialize -> super (line 35)
- ConsumableSlotModel._initialize -> self._addStringProperty (line 36)
- ConsumableSlotModel._initialize -> self._addBoolProperty (line 37)
- ConsumableSlotModel._initialize -> self._addStringProperty (line 38)
- ConsumableSlotModel._initialize -> self._addBoolProperty (line 39)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getBool [LOAD] (line 29)
- self._setBool [LOAD] (line 32)
- super()._initialize [LOAD] (line 35)
- self._addStringProperty [LOAD] (line 36)
- self._addBoolProperty [LOAD] (line 37)
- self._addStringProperty [LOAD] (line 38)
- self._addBoolProperty [LOAD] (line 39)

## Control flow and exception handling

- RETURN in ConsumableSlotModel.getDescription (line 11)
- RETURN in ConsumableSlotModel.getIsBuiltIn (line 17)
- RETURN in ConsumableSlotModel.getItemName (line 23)
- RETURN in ConsumableSlotModel.getIsBuyMoreDisabled (line 29)

## Name references

- super in ConsumableSlotModel.__init__ (line 8)
- ConsumableSlotModel in ConsumableSlotModel.__init__ (line 8)
- self in ConsumableSlotModel.__init__ (line 8)
- properties in ConsumableSlotModel.__init__ (line 8)
- commands in ConsumableSlotModel.__init__ (line 8)
- self in ConsumableSlotModel.getDescription (line 11)
- self in ConsumableSlotModel.setDescription (line 14)
- value in ConsumableSlotModel.setDescription (line 14)
- self in ConsumableSlotModel.getIsBuiltIn (line 17)
- self in ConsumableSlotModel.setIsBuiltIn (line 20)
- value in ConsumableSlotModel.setIsBuiltIn (line 20)
- self in ConsumableSlotModel.getItemName (line 23)
- self in ConsumableSlotModel.setItemName (line 26)
- value in ConsumableSlotModel.setItemName (line 26)
- self in ConsumableSlotModel.getIsBuyMoreDisabled (line 29)
- self in ConsumableSlotModel.setIsBuyMoreDisabled (line 32)
- value in ConsumableSlotModel.setIsBuyMoreDisabled (line 32)
- super in ConsumableSlotModel._initialize (line 35)
- ConsumableSlotModel in ConsumableSlotModel._initialize (line 35)
- self in ConsumableSlotModel._initialize (line 35)
- self in ConsumableSlotModel._initialize (line 36)
- self in ConsumableSlotModel._initialize (line 37)
- False in ConsumableSlotModel._initialize (line 37)
- self in ConsumableSlotModel._initialize (line 38)
- self in ConsumableSlotModel._initialize (line 39)
- False in ConsumableSlotModel._initialize (line 39)
