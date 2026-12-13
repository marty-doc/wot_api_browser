# Static script analysis

- Source: scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicle_menu_easy_equip_presenter.py
- Source type: loose
- Package: 
- SHA-1: b183d2e009b8c41d5f2c09bffd2e82770cb29586
- Status: **SOURCE_PARSED**
- Module: fun_random_vehicle_menu_easy_equip_presenter

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FunRandomEasyEquipMenuEntrySubPresenter — class (line 7)
  - Bases: BaseMenuEntrySubPresenter; IPrbListener
- FunRandomEasyEquipMenuEntrySubPresenter._getState — method (line 9)
  - Arguments: self
- FunRandomEasyEquipMenuEntrySubPresenter.onNavigate — method (line 12)
  - Arguments: self

## Imports and inheritance

- fun_random_vehicle_menu_easy_equip_presenter -> __future__ (IMPORTS, line 2)
- fun_random_vehicle_menu_easy_equip_presenter -> gui.prb_control.entities.base.listener (IMPORTS, line 3)
- fun_random_vehicle_menu_easy_equip_presenter -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter (IMPORTS, line 4)
- fun_random_vehicle_menu_easy_equip_presenter -> gui.impl.gen.view_models.views.lobby.hangar.vehicle_menu_model (IMPORTS, line 5)
- fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter -> BaseMenuEntrySubPresenter (INHERITS, line 7)
- fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter -> IPrbListener (INHERITS, line 7)

## Function and method calls


## Attribute access

- VehicleMenuModel.UNAVAILABLE [LOAD] (line 10)

## Control flow and exception handling

- RETURN in FunRandomEasyEquipMenuEntrySubPresenter._getState (line 10)

## Name references

- VehicleMenuModel in FunRandomEasyEquipMenuEntrySubPresenter._getState (line 10)
