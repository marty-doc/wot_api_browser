# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py
- Source type: loose
- Package: 
- SHA-1: cc3d830b1e29bc57cd59b5efe3c545dc2ad1c8e9
- Status: **SOURCE_PARSED**
- Module: veh_post_progression_entry_point_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehPostProgressionEntryPointTooltipModel — class (line 5)
  - Bases: ViewModel
- VehPostProgressionEntryPointTooltipModel.__slots__ — assignment (line 6)
- VehPostProgressionEntryPointTooltipModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=0)
- VehPostProgressionEntryPointTooltipModel.getModulesExplored — method (line 11)
  - Arguments: self
- VehPostProgressionEntryPointTooltipModel.setModulesExplored — method (line 14)
  - Arguments: self; value
- VehPostProgressionEntryPointTooltipModel.getModulesTotal — method (line 17)
  - Arguments: self
- VehPostProgressionEntryPointTooltipModel.setModulesTotal — method (line 20)
  - Arguments: self; value
- VehPostProgressionEntryPointTooltipModel.getHeader — method (line 23)
  - Arguments: self
- VehPostProgressionEntryPointTooltipModel.setHeader — method (line 26)
  - Arguments: self; value
- VehPostProgressionEntryPointTooltipModel.getDescription — method (line 29)
  - Arguments: self
- VehPostProgressionEntryPointTooltipModel.setDescription — method (line 32)
  - Arguments: self; value
- VehPostProgressionEntryPointTooltipModel.getStatus — method (line 35)
  - Arguments: self
- VehPostProgressionEntryPointTooltipModel.setStatus — method (line 38)
  - Arguments: self; value
- VehPostProgressionEntryPointTooltipModel.getHasVehiclesToUnlock — method (line 41)
  - Arguments: self
- VehPostProgressionEntryPointTooltipModel.setHasVehiclesToUnlock — method (line 44)
  - Arguments: self; value
- VehPostProgressionEntryPointTooltipModel._initialize — method (line 47)
  - Arguments: self

## Imports and inheritance

- veh_post_progression_entry_point_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- veh_post_progression_entry_point_tooltip_model -> gui.impl.gen (IMPORTS, line 3)
- veh_post_progression_entry_point_tooltip_model.VehPostProgressionEntryPointTooltipModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- VehPostProgressionEntryPointTooltipModel.__init__ -> super().__init__ (line 9)
- VehPostProgressionEntryPointTooltipModel.__init__ -> super (line 9)
- VehPostProgressionEntryPointTooltipModel.getModulesExplored -> self._getNumber (line 12)
- VehPostProgressionEntryPointTooltipModel.setModulesExplored -> self._setNumber (line 15)
- VehPostProgressionEntryPointTooltipModel.getModulesTotal -> self._getNumber (line 18)
- VehPostProgressionEntryPointTooltipModel.setModulesTotal -> self._setNumber (line 21)
- VehPostProgressionEntryPointTooltipModel.getHeader -> self._getResource (line 24)
- VehPostProgressionEntryPointTooltipModel.setHeader -> self._setResource (line 27)
- VehPostProgressionEntryPointTooltipModel.getDescription -> self._getResource (line 30)
- VehPostProgressionEntryPointTooltipModel.setDescription -> self._setResource (line 33)
- VehPostProgressionEntryPointTooltipModel.getStatus -> self._getResource (line 36)
- VehPostProgressionEntryPointTooltipModel.setStatus -> self._setResource (line 39)
- VehPostProgressionEntryPointTooltipModel.getHasVehiclesToUnlock -> self._getBool (line 42)
- VehPostProgressionEntryPointTooltipModel.setHasVehiclesToUnlock -> self._setBool (line 45)
- VehPostProgressionEntryPointTooltipModel._initialize -> super()._initialize (line 48)
- VehPostProgressionEntryPointTooltipModel._initialize -> super (line 48)
- VehPostProgressionEntryPointTooltipModel._initialize -> self._addNumberProperty (line 49)
- VehPostProgressionEntryPointTooltipModel._initialize -> self._addNumberProperty (line 50)
- VehPostProgressionEntryPointTooltipModel._initialize -> self._addResourceProperty (line 51)
- VehPostProgressionEntryPointTooltipModel._initialize -> R.invalid (line 51)
- VehPostProgressionEntryPointTooltipModel._initialize -> self._addResourceProperty (line 52)
- VehPostProgressionEntryPointTooltipModel._initialize -> R.invalid (line 52)
- VehPostProgressionEntryPointTooltipModel._initialize -> self._addResourceProperty (line 53)
- VehPostProgressionEntryPointTooltipModel._initialize -> R.invalid (line 53)
- VehPostProgressionEntryPointTooltipModel._initialize -> self._addBoolProperty (line 54)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getNumber [LOAD] (line 12)
- self._setNumber [LOAD] (line 15)
- self._getNumber [LOAD] (line 18)
- self._setNumber [LOAD] (line 21)
- self._getResource [LOAD] (line 24)
- self._setResource [LOAD] (line 27)
- self._getResource [LOAD] (line 30)
- self._setResource [LOAD] (line 33)
- self._getResource [LOAD] (line 36)
- self._setResource [LOAD] (line 39)
- self._getBool [LOAD] (line 42)
- self._setBool [LOAD] (line 45)
- super()._initialize [LOAD] (line 48)
- self._addNumberProperty [LOAD] (line 49)
- self._addNumberProperty [LOAD] (line 50)
- self._addResourceProperty [LOAD] (line 51)
- R.invalid [LOAD] (line 51)
- self._addResourceProperty [LOAD] (line 52)
- R.invalid [LOAD] (line 52)
- self._addResourceProperty [LOAD] (line 53)
- R.invalid [LOAD] (line 53)
- self._addBoolProperty [LOAD] (line 54)

## Control flow and exception handling

- RETURN in VehPostProgressionEntryPointTooltipModel.getModulesExplored (line 12)
- RETURN in VehPostProgressionEntryPointTooltipModel.getModulesTotal (line 18)
- RETURN in VehPostProgressionEntryPointTooltipModel.getHeader (line 24)
- RETURN in VehPostProgressionEntryPointTooltipModel.getDescription (line 30)
- RETURN in VehPostProgressionEntryPointTooltipModel.getStatus (line 36)
- RETURN in VehPostProgressionEntryPointTooltipModel.getHasVehiclesToUnlock (line 42)

## Name references

- super in VehPostProgressionEntryPointTooltipModel.__init__ (line 9)
- VehPostProgressionEntryPointTooltipModel in VehPostProgressionEntryPointTooltipModel.__init__ (line 9)
- self in VehPostProgressionEntryPointTooltipModel.__init__ (line 9)
- properties in VehPostProgressionEntryPointTooltipModel.__init__ (line 9)
- commands in VehPostProgressionEntryPointTooltipModel.__init__ (line 9)
- self in VehPostProgressionEntryPointTooltipModel.getModulesExplored (line 12)
- self in VehPostProgressionEntryPointTooltipModel.setModulesExplored (line 15)
- value in VehPostProgressionEntryPointTooltipModel.setModulesExplored (line 15)
- self in VehPostProgressionEntryPointTooltipModel.getModulesTotal (line 18)
- self in VehPostProgressionEntryPointTooltipModel.setModulesTotal (line 21)
- value in VehPostProgressionEntryPointTooltipModel.setModulesTotal (line 21)
- self in VehPostProgressionEntryPointTooltipModel.getHeader (line 24)
- self in VehPostProgressionEntryPointTooltipModel.setHeader (line 27)
- value in VehPostProgressionEntryPointTooltipModel.setHeader (line 27)
- self in VehPostProgressionEntryPointTooltipModel.getDescription (line 30)
- self in VehPostProgressionEntryPointTooltipModel.setDescription (line 33)
- value in VehPostProgressionEntryPointTooltipModel.setDescription (line 33)
- self in VehPostProgressionEntryPointTooltipModel.getStatus (line 36)
- self in VehPostProgressionEntryPointTooltipModel.setStatus (line 39)
- value in VehPostProgressionEntryPointTooltipModel.setStatus (line 39)
- self in VehPostProgressionEntryPointTooltipModel.getHasVehiclesToUnlock (line 42)
- self in VehPostProgressionEntryPointTooltipModel.setHasVehiclesToUnlock (line 45)
- value in VehPostProgressionEntryPointTooltipModel.setHasVehiclesToUnlock (line 45)
- super in VehPostProgressionEntryPointTooltipModel._initialize (line 48)
- VehPostProgressionEntryPointTooltipModel in VehPostProgressionEntryPointTooltipModel._initialize (line 48)
- self in VehPostProgressionEntryPointTooltipModel._initialize (line 48)
- self in VehPostProgressionEntryPointTooltipModel._initialize (line 49)
- self in VehPostProgressionEntryPointTooltipModel._initialize (line 50)
- self in VehPostProgressionEntryPointTooltipModel._initialize (line 51)
- R in VehPostProgressionEntryPointTooltipModel._initialize (line 51)
- self in VehPostProgressionEntryPointTooltipModel._initialize (line 52)
- R in VehPostProgressionEntryPointTooltipModel._initialize (line 52)
- self in VehPostProgressionEntryPointTooltipModel._initialize (line 53)
- R in VehPostProgressionEntryPointTooltipModel._initialize (line 53)
- self in VehPostProgressionEntryPointTooltipModel._initialize (line 54)
- False in VehPostProgressionEntryPointTooltipModel._initialize (line 54)
