# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.pyc
- Source type: loose
- Package: 
- SHA-1: e214dc4a70b862996e7d19e6771df48e07893c33
- Status: **BYTECODE_DECOMPILED**
- Module: vehicle_menu_key_bindings_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehicleMenuKeyBindingsModel — class (line 4)
  - Bases: ViewModel
- VehicleMenuKeyBindingsModel.__slots__ — assignment (line 5)
- VehicleMenuKeyBindingsModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=10); Num(n=0)
- VehicleMenuKeyBindingsModel.getRetrainCrew — method (line 10)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setRetrainCrew — method (line 13)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getQuickTraining — method (line 16)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setQuickTraining — method (line 19)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getReturnCrew — method (line 22)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setReturnCrew — method (line 25)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getAboutVehicle — method (line 28)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setAboutVehicle — method (line 31)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getUpgrades — method (line 34)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setUpgrades — method (line 37)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getCompare — method (line 40)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setCompare — method (line 43)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getResearch — method (line 46)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setResearch — method (line 49)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getArmor — method (line 52)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setArmor — method (line 55)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getQuickService — method (line 58)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setQuickService — method (line 61)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel.getCustomization — method (line 64)
  - Arguments: self
- VehicleMenuKeyBindingsModel.setCustomization — method (line 67)
  - Arguments: self; value
- VehicleMenuKeyBindingsModel._initialize — method (line 70)
  - Arguments: self

## Imports and inheritance

- vehicle_menu_key_bindings_model -> frameworks.wulf (IMPORTS, line 2)
- vehicle_menu_key_bindings_model.VehicleMenuKeyBindingsModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- VehicleMenuKeyBindingsModel.__init__ -> super().__init__ (line 8)
- VehicleMenuKeyBindingsModel.__init__ -> super (line 8)
- VehicleMenuKeyBindingsModel.getRetrainCrew -> self._getNumber (line 11)
- VehicleMenuKeyBindingsModel.setRetrainCrew -> self._setNumber (line 14)
- VehicleMenuKeyBindingsModel.getQuickTraining -> self._getNumber (line 17)
- VehicleMenuKeyBindingsModel.setQuickTraining -> self._setNumber (line 20)
- VehicleMenuKeyBindingsModel.getReturnCrew -> self._getNumber (line 23)
- VehicleMenuKeyBindingsModel.setReturnCrew -> self._setNumber (line 26)
- VehicleMenuKeyBindingsModel.getAboutVehicle -> self._getNumber (line 29)
- VehicleMenuKeyBindingsModel.setAboutVehicle -> self._setNumber (line 32)
- VehicleMenuKeyBindingsModel.getUpgrades -> self._getNumber (line 35)
- VehicleMenuKeyBindingsModel.setUpgrades -> self._setNumber (line 38)
- VehicleMenuKeyBindingsModel.getCompare -> self._getNumber (line 41)
- VehicleMenuKeyBindingsModel.setCompare -> self._setNumber (line 44)
- VehicleMenuKeyBindingsModel.getResearch -> self._getNumber (line 47)
- VehicleMenuKeyBindingsModel.setResearch -> self._setNumber (line 50)
- VehicleMenuKeyBindingsModel.getArmor -> self._getNumber (line 53)
- VehicleMenuKeyBindingsModel.setArmor -> self._setNumber (line 56)
- VehicleMenuKeyBindingsModel.getQuickService -> self._getNumber (line 59)
- VehicleMenuKeyBindingsModel.setQuickService -> self._setNumber (line 62)
- VehicleMenuKeyBindingsModel.getCustomization -> self._getNumber (line 65)
- VehicleMenuKeyBindingsModel.setCustomization -> self._setNumber (line 68)
- VehicleMenuKeyBindingsModel._initialize -> super()._initialize (line 71)
- VehicleMenuKeyBindingsModel._initialize -> super (line 71)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 72)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 73)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 74)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 75)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 76)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 77)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 78)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 79)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 80)
- VehicleMenuKeyBindingsModel._initialize -> self._addNumberProperty (line 81)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getNumber [LOAD] (line 17)
- self._setNumber [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- self._getNumber [LOAD] (line 29)
- self._setNumber [LOAD] (line 32)
- self._getNumber [LOAD] (line 35)
- self._setNumber [LOAD] (line 38)
- self._getNumber [LOAD] (line 41)
- self._setNumber [LOAD] (line 44)
- self._getNumber [LOAD] (line 47)
- self._setNumber [LOAD] (line 50)
- self._getNumber [LOAD] (line 53)
- self._setNumber [LOAD] (line 56)
- self._getNumber [LOAD] (line 59)
- self._setNumber [LOAD] (line 62)
- self._getNumber [LOAD] (line 65)
- self._setNumber [LOAD] (line 68)
- super()._initialize [LOAD] (line 71)
- self._addNumberProperty [LOAD] (line 72)
- self._addNumberProperty [LOAD] (line 73)
- self._addNumberProperty [LOAD] (line 74)
- self._addNumberProperty [LOAD] (line 75)
- self._addNumberProperty [LOAD] (line 76)
- self._addNumberProperty [LOAD] (line 77)
- self._addNumberProperty [LOAD] (line 78)
- self._addNumberProperty [LOAD] (line 79)
- self._addNumberProperty [LOAD] (line 80)
- self._addNumberProperty [LOAD] (line 81)

## Control flow and exception handling

- RETURN in VehicleMenuKeyBindingsModel.getRetrainCrew (line 11)
- RETURN in VehicleMenuKeyBindingsModel.getQuickTraining (line 17)
- RETURN in VehicleMenuKeyBindingsModel.getReturnCrew (line 23)
- RETURN in VehicleMenuKeyBindingsModel.getAboutVehicle (line 29)
- RETURN in VehicleMenuKeyBindingsModel.getUpgrades (line 35)
- RETURN in VehicleMenuKeyBindingsModel.getCompare (line 41)
- RETURN in VehicleMenuKeyBindingsModel.getResearch (line 47)
- RETURN in VehicleMenuKeyBindingsModel.getArmor (line 53)
- RETURN in VehicleMenuKeyBindingsModel.getQuickService (line 59)
- RETURN in VehicleMenuKeyBindingsModel.getCustomization (line 65)

## Name references

- super in VehicleMenuKeyBindingsModel.__init__ (line 8)
- VehicleMenuKeyBindingsModel in VehicleMenuKeyBindingsModel.__init__ (line 8)
- self in VehicleMenuKeyBindingsModel.__init__ (line 8)
- properties in VehicleMenuKeyBindingsModel.__init__ (line 8)
- commands in VehicleMenuKeyBindingsModel.__init__ (line 8)
- self in VehicleMenuKeyBindingsModel.getRetrainCrew (line 11)
- self in VehicleMenuKeyBindingsModel.setRetrainCrew (line 14)
- value in VehicleMenuKeyBindingsModel.setRetrainCrew (line 14)
- self in VehicleMenuKeyBindingsModel.getQuickTraining (line 17)
- self in VehicleMenuKeyBindingsModel.setQuickTraining (line 20)
- value in VehicleMenuKeyBindingsModel.setQuickTraining (line 20)
- self in VehicleMenuKeyBindingsModel.getReturnCrew (line 23)
- self in VehicleMenuKeyBindingsModel.setReturnCrew (line 26)
- value in VehicleMenuKeyBindingsModel.setReturnCrew (line 26)
- self in VehicleMenuKeyBindingsModel.getAboutVehicle (line 29)
- self in VehicleMenuKeyBindingsModel.setAboutVehicle (line 32)
- value in VehicleMenuKeyBindingsModel.setAboutVehicle (line 32)
- self in VehicleMenuKeyBindingsModel.getUpgrades (line 35)
- self in VehicleMenuKeyBindingsModel.setUpgrades (line 38)
- value in VehicleMenuKeyBindingsModel.setUpgrades (line 38)
- self in VehicleMenuKeyBindingsModel.getCompare (line 41)
- self in VehicleMenuKeyBindingsModel.setCompare (line 44)
- value in VehicleMenuKeyBindingsModel.setCompare (line 44)
- self in VehicleMenuKeyBindingsModel.getResearch (line 47)
- self in VehicleMenuKeyBindingsModel.setResearch (line 50)
- value in VehicleMenuKeyBindingsModel.setResearch (line 50)
- self in VehicleMenuKeyBindingsModel.getArmor (line 53)
- self in VehicleMenuKeyBindingsModel.setArmor (line 56)
- value in VehicleMenuKeyBindingsModel.setArmor (line 56)
- self in VehicleMenuKeyBindingsModel.getQuickService (line 59)
- self in VehicleMenuKeyBindingsModel.setQuickService (line 62)
- value in VehicleMenuKeyBindingsModel.setQuickService (line 62)
- self in VehicleMenuKeyBindingsModel.getCustomization (line 65)
- self in VehicleMenuKeyBindingsModel.setCustomization (line 68)
- value in VehicleMenuKeyBindingsModel.setCustomization (line 68)
- super in VehicleMenuKeyBindingsModel._initialize (line 71)
- VehicleMenuKeyBindingsModel in VehicleMenuKeyBindingsModel._initialize (line 71)
- self in VehicleMenuKeyBindingsModel._initialize (line 71)
- self in VehicleMenuKeyBindingsModel._initialize (line 72)
- self in VehicleMenuKeyBindingsModel._initialize (line 73)
- self in VehicleMenuKeyBindingsModel._initialize (line 74)
- self in VehicleMenuKeyBindingsModel._initialize (line 75)
- self in VehicleMenuKeyBindingsModel._initialize (line 76)
- self in VehicleMenuKeyBindingsModel._initialize (line 77)
- self in VehicleMenuKeyBindingsModel._initialize (line 78)
- self in VehicleMenuKeyBindingsModel._initialize (line 79)
- self in VehicleMenuKeyBindingsModel._initialize (line 80)
- self in VehicleMenuKeyBindingsModel._initialize (line 81)
