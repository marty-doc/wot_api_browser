# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.pyc
- Source type: loose
- Package: 
- SHA-1: 17fac52b0b44c39e26d537c97fa9e9da8539ac36
- Status: **BYTECODE_DECOMPILED**
- Module: ammunition_items_section

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AmmunitionItemsSection — class (line 5)
  - Bases: ViewModel
- AmmunitionItemsSection.__slots__ — assignment (line 6)
- AmmunitionItemsSection.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=0)
- AmmunitionItemsSection.getType — method (line 11)
  - Arguments: self
- AmmunitionItemsSection.setType — method (line 14)
  - Arguments: self; value
- AmmunitionItemsSection.getName — method (line 17)
  - Arguments: self
- AmmunitionItemsSection.setName — method (line 20)
  - Arguments: self; value
- AmmunitionItemsSection.getVehicle — method (line 23)
  - Arguments: self
- AmmunitionItemsSection.setVehicle — method (line 26)
  - Arguments: self; value
- AmmunitionItemsSection.getVehicleType — method (line 29)
  - Arguments: self
- AmmunitionItemsSection.setVehicleType — method (line 32)
  - Arguments: self; value
- AmmunitionItemsSection.getNewItemsCount — method (line 35)
  - Arguments: self
- AmmunitionItemsSection.setNewItemsCount — method (line 38)
  - Arguments: self; value
- AmmunitionItemsSection.getSlots — method (line 41)
  - Arguments: self
- AmmunitionItemsSection.setSlots — method (line 44)
  - Arguments: self; value
- AmmunitionItemsSection.getSlotsType — staticmethod (line 47)
  - Decorators: Name(id='staticmethod', ctx=Load())
- AmmunitionItemsSection._initialize — method (line 51)
  - Arguments: self

## Imports and inheritance

- ammunition_items_section -> frameworks.wulf (IMPORTS, line 2)
- ammunition_items_section -> gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot (IMPORTS, line 3)
- ammunition_items_section.AmmunitionItemsSection -> ViewModel (INHERITS, line 5)

## Function and method calls

- AmmunitionItemsSection.__init__ -> super().__init__ (line 9)
- AmmunitionItemsSection.__init__ -> super (line 9)
- AmmunitionItemsSection.getType -> self._getString (line 12)
- AmmunitionItemsSection.setType -> self._setString (line 15)
- AmmunitionItemsSection.getName -> self._getString (line 18)
- AmmunitionItemsSection.setName -> self._setString (line 21)
- AmmunitionItemsSection.getVehicle -> self._getString (line 24)
- AmmunitionItemsSection.setVehicle -> self._setString (line 27)
- AmmunitionItemsSection.getVehicleType -> self._getString (line 30)
- AmmunitionItemsSection.setVehicleType -> self._setString (line 33)
- AmmunitionItemsSection.getNewItemsCount -> self._getNumber (line 36)
- AmmunitionItemsSection.setNewItemsCount -> self._setNumber (line 39)
- AmmunitionItemsSection.getSlots -> self._getArray (line 42)
- AmmunitionItemsSection.setSlots -> self._setArray (line 45)
- AmmunitionItemsSection._initialize -> super()._initialize (line 52)
- AmmunitionItemsSection._initialize -> super (line 52)
- AmmunitionItemsSection._initialize -> self._addStringProperty (line 53)
- AmmunitionItemsSection._initialize -> self._addStringProperty (line 54)
- AmmunitionItemsSection._initialize -> self._addStringProperty (line 55)
- AmmunitionItemsSection._initialize -> self._addStringProperty (line 56)
- AmmunitionItemsSection._initialize -> self._addNumberProperty (line 57)
- AmmunitionItemsSection._initialize -> self._addArrayProperty (line 58)
- AmmunitionItemsSection._initialize -> Array (line 58)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getString [LOAD] (line 12)
- self._setString [LOAD] (line 15)
- self._getString [LOAD] (line 18)
- self._setString [LOAD] (line 21)
- self._getString [LOAD] (line 24)
- self._setString [LOAD] (line 27)
- self._getString [LOAD] (line 30)
- self._setString [LOAD] (line 33)
- self._getNumber [LOAD] (line 36)
- self._setNumber [LOAD] (line 39)
- self._getArray [LOAD] (line 42)
- self._setArray [LOAD] (line 45)
- super()._initialize [LOAD] (line 52)
- self._addStringProperty [LOAD] (line 53)
- self._addStringProperty [LOAD] (line 54)
- self._addStringProperty [LOAD] (line 55)
- self._addStringProperty [LOAD] (line 56)
- self._addNumberProperty [LOAD] (line 57)
- self._addArrayProperty [LOAD] (line 58)

## Control flow and exception handling

- RETURN in AmmunitionItemsSection.getType (line 12)
- RETURN in AmmunitionItemsSection.getName (line 18)
- RETURN in AmmunitionItemsSection.getVehicle (line 24)
- RETURN in AmmunitionItemsSection.getVehicleType (line 30)
- RETURN in AmmunitionItemsSection.getNewItemsCount (line 36)
- RETURN in AmmunitionItemsSection.getSlots (line 42)
- RETURN in AmmunitionItemsSection.getSlotsType (line 49)

## Name references

- super in AmmunitionItemsSection.__init__ (line 9)
- AmmunitionItemsSection in AmmunitionItemsSection.__init__ (line 9)
- self in AmmunitionItemsSection.__init__ (line 9)
- properties in AmmunitionItemsSection.__init__ (line 9)
- commands in AmmunitionItemsSection.__init__ (line 9)
- self in AmmunitionItemsSection.getType (line 12)
- self in AmmunitionItemsSection.setType (line 15)
- value in AmmunitionItemsSection.setType (line 15)
- self in AmmunitionItemsSection.getName (line 18)
- self in AmmunitionItemsSection.setName (line 21)
- value in AmmunitionItemsSection.setName (line 21)
- self in AmmunitionItemsSection.getVehicle (line 24)
- self in AmmunitionItemsSection.setVehicle (line 27)
- value in AmmunitionItemsSection.setVehicle (line 27)
- self in AmmunitionItemsSection.getVehicleType (line 30)
- self in AmmunitionItemsSection.setVehicleType (line 33)
- value in AmmunitionItemsSection.setVehicleType (line 33)
- self in AmmunitionItemsSection.getNewItemsCount (line 36)
- self in AmmunitionItemsSection.setNewItemsCount (line 39)
- value in AmmunitionItemsSection.setNewItemsCount (line 39)
- self in AmmunitionItemsSection.getSlots (line 42)
- self in AmmunitionItemsSection.setSlots (line 45)
- value in AmmunitionItemsSection.setSlots (line 45)
- BaseAmmunitionSlot in AmmunitionItemsSection.getSlotsType (line 49)
- super in AmmunitionItemsSection._initialize (line 52)
- AmmunitionItemsSection in AmmunitionItemsSection._initialize (line 52)
- self in AmmunitionItemsSection._initialize (line 52)
- self in AmmunitionItemsSection._initialize (line 53)
- self in AmmunitionItemsSection._initialize (line 54)
- self in AmmunitionItemsSection._initialize (line 55)
- self in AmmunitionItemsSection._initialize (line 56)
- self in AmmunitionItemsSection._initialize (line 57)
- self in AmmunitionItemsSection._initialize (line 58)
- Array in AmmunitionItemsSection._initialize (line 58)
