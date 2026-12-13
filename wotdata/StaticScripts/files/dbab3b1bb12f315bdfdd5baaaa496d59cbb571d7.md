# Static script analysis

- Source: scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/about_vehicle_entry_sub_presenter.py
- Source type: loose
- Package: 
- SHA-1: 7176c6636f8e08516efa010de59a1ad8d33afdff
- Status: **SOURCE_PARSED**
- Module: about_vehicle_entry_sub_presenter

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AboutVehicleEntrySubPresenter — class (line 10)
  - Bases: BaseMenuEntrySubPresenter; IPrbListener
- AboutVehicleEntrySubPresenter.onNavigate — method (line 12)
  - Arguments: self
- AboutVehicleEntrySubPresenter._getListeners — method (line 15)
  - Arguments: self
- AboutVehicleEntrySubPresenter._getEvents — method (line 18)
  - Arguments: self
- AboutVehicleEntrySubPresenter._getState — method (line 21)
  - Arguments: self
- AboutVehicleEntrySubPresenter.__onPrbEntitySwitched — method (line 27)
  - Arguments: self; _
- AboutVehicleEntrySubPresenter.__onCameraEnabledChange — method (line 30)
  - Arguments: self; _

## Imports and inheritance

- about_vehicle_entry_sub_presenter -> __future__ (IMPORTS, line 2)
- about_vehicle_entry_sub_presenter -> CurrentVehicle (IMPORTS, line 3)
- about_vehicle_entry_sub_presenter -> gui.impl.gen.view_models.views.lobby.hangar.vehicle_menu_model (IMPORTS, line 4)
- about_vehicle_entry_sub_presenter -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter (IMPORTS, line 5)
- about_vehicle_entry_sub_presenter -> gui.prb_control.entities.base.listener (IMPORTS, line 6)
- about_vehicle_entry_sub_presenter -> gui.shared (IMPORTS, line 7)
- about_vehicle_entry_sub_presenter -> gui.shared.event_dispatcher (IMPORTS, line 8)
- about_vehicle_entry_sub_presenter.AboutVehicleEntrySubPresenter -> BaseMenuEntrySubPresenter (INHERITS, line 10)
- about_vehicle_entry_sub_presenter.AboutVehicleEntrySubPresenter -> IPrbListener (INHERITS, line 10)

## Function and method calls

- AboutVehicleEntrySubPresenter.onNavigate -> showVehicleHubOverview (line 13)
- AboutVehicleEntrySubPresenter._getState -> g_currentVehicle.isInBattle (line 22)
- AboutVehicleEntrySubPresenter.__onPrbEntitySwitched -> self.packEntry (line 28)
- AboutVehicleEntrySubPresenter.__onCameraEnabledChange -> self.packEntry (line 31)

## Attribute access

- g_currentVehicle.item.intCD [LOAD] (line 13)
- g_currentVehicle.item [LOAD] (line 13)
- events.PrebattleEvent.SWITCHED [LOAD] (line 16)
- events.PrebattleEvent [LOAD] (line 16)
- self.__onPrbEntitySwitched [LOAD] (line 16)
- EVENT_BUS_SCOPE.LOBBY [LOAD] (line 16)
- self._cameraController.onEnabledChange [LOAD] (line 19)
- self._cameraController [LOAD] (line 19)
- self.__onCameraEnabledChange [LOAD] (line 19)
- g_currentVehicle.item [LOAD] (line 22)
- g_currentVehicle.isInBattle [LOAD] (line 22)
- VehicleMenuModel.DISABLED [LOAD] (line 23)
- VehicleMenuModel.ENABLED [LOAD] (line 25)
- self.packEntry [LOAD] (line 28)
- self.packEntry [LOAD] (line 31)

## Control flow and exception handling

- RETURN in AboutVehicleEntrySubPresenter._getListeners (line 16)
- RETURN in AboutVehicleEntrySubPresenter._getEvents (line 19)
- IF in AboutVehicleEntrySubPresenter._getState (line 22)
- RETURN in AboutVehicleEntrySubPresenter._getState (line 23)
- RETURN in AboutVehicleEntrySubPresenter._getState (line 25)

## Name references

- showVehicleHubOverview in AboutVehicleEntrySubPresenter.onNavigate (line 13)
- g_currentVehicle in AboutVehicleEntrySubPresenter.onNavigate (line 13)
- events in AboutVehicleEntrySubPresenter._getListeners (line 16)
- self in AboutVehicleEntrySubPresenter._getListeners (line 16)
- EVENT_BUS_SCOPE in AboutVehicleEntrySubPresenter._getListeners (line 16)
- self in AboutVehicleEntrySubPresenter._getEvents (line 19)
- self in AboutVehicleEntrySubPresenter._getEvents (line 19)
- g_currentVehicle in AboutVehicleEntrySubPresenter._getState (line 22)
- None in AboutVehicleEntrySubPresenter._getState (line 22)
- g_currentVehicle in AboutVehicleEntrySubPresenter._getState (line 22)
- VehicleMenuModel in AboutVehicleEntrySubPresenter._getState (line 23)
- VehicleMenuModel in AboutVehicleEntrySubPresenter._getState (line 25)
- self in AboutVehicleEntrySubPresenter.__onPrbEntitySwitched (line 28)
- self in AboutVehicleEntrySubPresenter.__onCameraEnabledChange (line 31)
