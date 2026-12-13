# Static script analysis

- Source: scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_events.py
- Source type: loose
- Package: 
- SHA-1: e4b446386e2456eb7bf5c5c213d872d21b367e23
- Status: **SOURCE_PARSED**
- Module: mechanic_events

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ShellParamsSwitcherStatesEvents — class (line 12)
  - Bases: MechanicStatesEvents
- ShellParamsSwitcherStatesEvents._createCoreIntegration — method (line 14)
  - Arguments: self
- ShellParamsSwitcherStatesCoreIntegration — class (line 18)
  - Bases: VehicleComponentEventsCoreIntegration; IMechanicStatesListenerLogic
- ShellParamsSwitcherStatesCoreIntegration.onStatePrepared — method (line 20)
  - Arguments: self; state
  - Decorators: Name(id='eventHandler', ctx=Load())
- ShellParamsSwitcherStatesCoreIntegration.onStateObservation — method (line 24)
  - Arguments: self; state
  - Decorators: Name(id='eventHandler', ctx=Load())
- ShellParamsSwitcherStatesCoreIntegration.__postShellParamsSwitcherChangedEvent — method (line 28)
  - Arguments: self; isActive; lastActiveShotTimestamp
  - Decorators: Call(func=Name(id='last_cached_method', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)

## Imports and inheritance

- mechanic_events -> __future__ (IMPORTS, line 2)
- mechanic_events -> typing (IMPORTS, line 3)
- mechanic_events -> cache (IMPORTS, line 4)
- mechanic_events -> cgf_events (IMPORTS, line 5)
- mechanic_events -> events_handler (IMPORTS, line 6)
- mechanic_events -> vehicles.components.component_events (IMPORTS, line 7)
- mechanic_events -> vehicles.mechanics.mechanic_states (IMPORTS, line 8)
- mechanic_events -> vehicles.mechanics.gun_mechanics.shell_params_switcher (IMPORTS, line 10)
- mechanic_events.ShellParamsSwitcherStatesEvents -> MechanicStatesEvents (INHERITS, line 12)
- mechanic_events.ShellParamsSwitcherStatesCoreIntegration -> VehicleComponentEventsCoreIntegration (INHERITS, line 18)
- mechanic_events.ShellParamsSwitcherStatesCoreIntegration -> IMechanicStatesListenerLogic (INHERITS, line 18)

## Function and method calls

- ShellParamsSwitcherStatesEvents._createCoreIntegration -> ShellParamsSwitcherStatesCoreIntegration (line 15)
- ShellParamsSwitcherStatesEvents._createCoreIntegration -> self._getComponent (line 15)
- ShellParamsSwitcherStatesCoreIntegration.onStatePrepared -> self.__postShellParamsSwitcherChangedEvent (line 22)
- ShellParamsSwitcherStatesCoreIntegration.onStateObservation -> self.__postShellParamsSwitcherChangedEvent (line 26)
- ShellParamsSwitcherStatesCoreIntegration.__postShellParamsSwitcherChangedEvent -> gun_events.postVehicularVariablesChangedEvent (line 30)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 9)
- self._getComponent [LOAD] (line 15)
- self.__postShellParamsSwitcherChangedEvent [LOAD] (line 22)
- state.isActive [LOAD] (line 22)
- state.lastActiveShotTimestamp [LOAD] (line 22)
- self.__postShellParamsSwitcherChangedEvent [LOAD] (line 26)
- state.isActive [LOAD] (line 26)
- state.lastActiveShotTimestamp [LOAD] (line 26)
- gun_events.postVehicularVariablesChangedEvent [LOAD] (line 30)
- self._spaceID [LOAD] (line 30)
- self._vehicleID [LOAD] (line 30)
- self._slotName [LOAD] (line 30)

## Control flow and exception handling

- IF in mechanic_events (line 9)
- RETURN in ShellParamsSwitcherStatesEvents._createCoreIntegration (line 15)

## Name references

- typing in mechanic_events (line 9)
- ShellParamsSwitcherStatesCoreIntegration in ShellParamsSwitcherStatesEvents._createCoreIntegration (line 15)
- self in ShellParamsSwitcherStatesEvents._createCoreIntegration (line 15)
- self in ShellParamsSwitcherStatesEvents._createCoreIntegration (line 15)
- self in ShellParamsSwitcherStatesCoreIntegration.onStatePrepared (line 22)
- state in ShellParamsSwitcherStatesCoreIntegration.onStatePrepared (line 22)
- state in ShellParamsSwitcherStatesCoreIntegration.onStatePrepared (line 22)
- self in ShellParamsSwitcherStatesCoreIntegration.onStateObservation (line 26)
- state in ShellParamsSwitcherStatesCoreIntegration.onStateObservation (line 26)
- state in ShellParamsSwitcherStatesCoreIntegration.onStateObservation (line 26)
- gun_events in ShellParamsSwitcherStatesCoreIntegration.__postShellParamsSwitcherChangedEvent (line 30)
- self in ShellParamsSwitcherStatesCoreIntegration.__postShellParamsSwitcherChangedEvent (line 30)
- self in ShellParamsSwitcherStatesCoreIntegration.__postShellParamsSwitcherChangedEvent (line 30)
- self in ShellParamsSwitcherStatesCoreIntegration.__postShellParamsSwitcherChangedEvent (line 30)
- isActive in ShellParamsSwitcherStatesCoreIntegration.__postShellParamsSwitcherChangedEvent (line 30)
- lastActiveShotTimestamp in ShellParamsSwitcherStatesCoreIntegration.__postShellParamsSwitcherChangedEvent (line 31)
