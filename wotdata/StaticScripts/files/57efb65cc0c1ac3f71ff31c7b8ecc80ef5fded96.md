# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_shell_ammunition_slot.py
- Source type: loose
- Package: 
- SHA-1: 92805978357377fe50fe7287bae1f4cec5ee2aa3
- Status: **SOURCE_PARSED**
- Module: compare_toggle_shell_ammunition_slot

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CompareToggleShellAmmunitionSlot — class (line 6)
  - Bases: CompareToggleAmmunitionSlot
- CompareToggleShellAmmunitionSlot.__slots__ — assignment (line 7)
- CompareToggleShellAmmunitionSlot.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=16); Num(n=0)
- CompareToggleShellAmmunitionSlot.getMechanics — method (line 12)
  - Arguments: self
- CompareToggleShellAmmunitionSlot.setMechanics — method (line 15)
  - Arguments: self; value
- CompareToggleShellAmmunitionSlot.getMechanicsType — staticmethod (line 18)
  - Decorators: Name(id='staticmethod', ctx=Load())
- CompareToggleShellAmmunitionSlot._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- compare_toggle_shell_ammunition_slot -> frameworks.wulf (IMPORTS, line 2)
- compare_toggle_shell_ammunition_slot -> gui.impl.gen.view_models.common.vehicle_mechanic_model (IMPORTS, line 3)
- compare_toggle_shell_ammunition_slot -> gui.impl.gen.view_models.views.lobby.tank_setup.common.compare_toggle_ammunition_slot (IMPORTS, line 4)
- compare_toggle_shell_ammunition_slot.CompareToggleShellAmmunitionSlot -> CompareToggleAmmunitionSlot (INHERITS, line 6)

## Function and method calls

- CompareToggleShellAmmunitionSlot.__init__ -> super().__init__ (line 10)
- CompareToggleShellAmmunitionSlot.__init__ -> super (line 10)
- CompareToggleShellAmmunitionSlot.getMechanics -> self._getArray (line 13)
- CompareToggleShellAmmunitionSlot.setMechanics -> self._setArray (line 16)
- CompareToggleShellAmmunitionSlot._initialize -> super()._initialize (line 23)
- CompareToggleShellAmmunitionSlot._initialize -> super (line 23)
- CompareToggleShellAmmunitionSlot._initialize -> self._addArrayProperty (line 24)
- CompareToggleShellAmmunitionSlot._initialize -> Array (line 24)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getArray [LOAD] (line 13)
- self._setArray [LOAD] (line 16)
- super()._initialize [LOAD] (line 23)
- self._addArrayProperty [LOAD] (line 24)

## Control flow and exception handling

- RETURN in CompareToggleShellAmmunitionSlot.getMechanics (line 13)
- RETURN in CompareToggleShellAmmunitionSlot.getMechanicsType (line 20)

## Name references

- super in CompareToggleShellAmmunitionSlot.__init__ (line 10)
- CompareToggleShellAmmunitionSlot in CompareToggleShellAmmunitionSlot.__init__ (line 10)
- self in CompareToggleShellAmmunitionSlot.__init__ (line 10)
- properties in CompareToggleShellAmmunitionSlot.__init__ (line 10)
- commands in CompareToggleShellAmmunitionSlot.__init__ (line 10)
- self in CompareToggleShellAmmunitionSlot.getMechanics (line 13)
- self in CompareToggleShellAmmunitionSlot.setMechanics (line 16)
- value in CompareToggleShellAmmunitionSlot.setMechanics (line 16)
- VehicleMechanicModel in CompareToggleShellAmmunitionSlot.getMechanicsType (line 20)
- super in CompareToggleShellAmmunitionSlot._initialize (line 23)
- CompareToggleShellAmmunitionSlot in CompareToggleShellAmmunitionSlot._initialize (line 23)
- self in CompareToggleShellAmmunitionSlot._initialize (line 23)
- self in CompareToggleShellAmmunitionSlot._initialize (line 24)
- Array in CompareToggleShellAmmunitionSlot._initialize (line 24)
