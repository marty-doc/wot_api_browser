# Static script analysis

- Source: scripts/client/fun_random/gui/vehicle_view_states.py
- Source type: loose
- Package: 
- SHA-1: d1224921a3627e3cb5986c0d0dc444ae95494602
- Status: **SOURCE_PARSED**
- Module: vehicle_view_states

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FunRandomVehicleViewState — class (line 7)
  - Bases: SelectedViewState; FunSubModesWatcher
- FunRandomVehicleViewState.isSuitableVehicle — classmethod (line 9)
  - Arguments: cls; vehicle
  - Decorators: Name(id='classmethod', ctx=Load())
- FunRandomVehicleViewState.setCustomizationVisible — method (line 13)
  - Arguments: self; customizationVisible
- FunRandomVehicleViewState.setEliteShown — method (line 16)
  - Arguments: self; eliteShown
- FunRandomVehicleViewState.setLevelShown — method (line 19)
  - Arguments: self; levelShown
- FunRandomVehicleViewState.setMaintenanceVisible — method (line 22)
  - Arguments: self; maintenanceVisible
- FunRandomVehicleViewState.setRoleShown — method (line 25)
  - Arguments: self; roleShown
- FunRandomVehicleViewState._resolveVehicleState — method (line 28)
  - Arguments: self; vehicle
- FunRandomVehicleViewState.__resolveStateByCurrentSubMode — method (line 32)
  - Arguments: self; vehicle
  - Decorators: Call(func=Name(id='hasDesiredSubMode', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)

## Imports and inheritance

- vehicle_view_states -> __future__ (IMPORTS, line 2)
- vehicle_view_states -> fun_random.gui.feature.util.fun_mixins (IMPORTS, line 3)
- vehicle_view_states -> fun_random.gui.feature.util.fun_wrappers (IMPORTS, line 4)
- vehicle_view_states -> gui.vehicle_view_states (IMPORTS, line 5)
- vehicle_view_states.FunRandomVehicleViewState -> SelectedViewState (INHERITS, line 7)
- vehicle_view_states.FunRandomVehicleViewState -> FunSubModesWatcher (INHERITS, line 7)

## Function and method calls

- FunRandomVehicleViewState.isSuitableVehicle -> cls._funRandomCtrl.isOnlyFunRandomVehicle (line 11)
- FunRandomVehicleViewState._resolveVehicleState -> super()._resolveVehicleState (line 29)
- FunRandomVehicleViewState._resolveVehicleState -> super (line 29)
- FunRandomVehicleViewState._resolveVehicleState -> self.__resolveStateByCurrentSubMode (line 30)
- FunRandomVehicleViewState.__resolveStateByCurrentSubMode -> self.getDesiredSubMode().resolveVehicleViewState (line 34)
- FunRandomVehicleViewState.__resolveStateByCurrentSubMode -> self.getDesiredSubMode (line 34)

## Attribute access

- cls._funRandomCtrl.isOnlyFunRandomVehicle [LOAD] (line 11)
- cls._funRandomCtrl [LOAD] (line 11)
- vehicle.item [LOAD] (line 11)
- self._isCustomizationVisible [STORE] (line 14)
- self._isEliteShown [STORE] (line 17)
- self._isLevelShown [STORE] (line 20)
- self._isMaintenanceVisible [STORE] (line 23)
- self._isRoleShown [STORE] (line 26)
- super()._resolveVehicleState [LOAD] (line 29)
- self.__resolveStateByCurrentSubMode [LOAD] (line 30)
- self.getDesiredSubMode().resolveVehicleViewState [LOAD] (line 34)
- self.getDesiredSubMode [LOAD] (line 34)

## Control flow and exception handling

- RETURN in FunRandomVehicleViewState.isSuitableVehicle (line 11)
- ATTRIBUTE_ASSIGNMENT in FunRandomVehicleViewState.setCustomizationVisible (line 14)
- ATTRIBUTE_ASSIGNMENT in FunRandomVehicleViewState.setEliteShown (line 17)
- ATTRIBUTE_ASSIGNMENT in FunRandomVehicleViewState.setLevelShown (line 20)
- ATTRIBUTE_ASSIGNMENT in FunRandomVehicleViewState.setMaintenanceVisible (line 23)
- ATTRIBUTE_ASSIGNMENT in FunRandomVehicleViewState.setRoleShown (line 26)

## Name references

- cls in FunRandomVehicleViewState.isSuitableVehicle (line 11)
- vehicle in FunRandomVehicleViewState.isSuitableVehicle (line 11)
- self in FunRandomVehicleViewState.setCustomizationVisible (line 14)
- customizationVisible in FunRandomVehicleViewState.setCustomizationVisible (line 14)
- self in FunRandomVehicleViewState.setEliteShown (line 17)
- eliteShown in FunRandomVehicleViewState.setEliteShown (line 17)
- self in FunRandomVehicleViewState.setLevelShown (line 20)
- levelShown in FunRandomVehicleViewState.setLevelShown (line 20)
- self in FunRandomVehicleViewState.setMaintenanceVisible (line 23)
- maintenanceVisible in FunRandomVehicleViewState.setMaintenanceVisible (line 23)
- self in FunRandomVehicleViewState.setRoleShown (line 26)
- roleShown in FunRandomVehicleViewState.setRoleShown (line 26)
- super in FunRandomVehicleViewState._resolveVehicleState (line 29)
- FunRandomVehicleViewState in FunRandomVehicleViewState._resolveVehicleState (line 29)
- self in FunRandomVehicleViewState._resolveVehicleState (line 29)
- vehicle in FunRandomVehicleViewState._resolveVehicleState (line 29)
- self in FunRandomVehicleViewState._resolveVehicleState (line 30)
- vehicle in FunRandomVehicleViewState._resolveVehicleState (line 30)
- self in FunRandomVehicleViewState.__resolveStateByCurrentSubMode (line 34)
- self in FunRandomVehicleViewState.__resolveStateByCurrentSubMode (line 34)
- vehicle in FunRandomVehicleViewState.__resolveStateByCurrentSubMode (line 34)
