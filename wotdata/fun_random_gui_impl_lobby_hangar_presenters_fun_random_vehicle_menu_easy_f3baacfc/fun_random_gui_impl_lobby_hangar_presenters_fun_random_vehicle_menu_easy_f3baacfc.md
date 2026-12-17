# fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter runtime API

- Module: fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:56Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "FunRandomEasyEquipMenuEntrySubPresenter", 
    "IPrbListener", 
    "VehicleMenuModel", 
    "absolute_import"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseMenuEntrySubPresenter__hangarSpace", 
    "_cameraController", 
    "_getMenuEntryState", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter.packEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getState", 
    "onNavigate"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicle_menu_easy_equip_presenter.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicle_menu_easy_equip_presenter.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel.getMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel.getMenuEntriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel.setMenuEntries

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter._getState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.FunRandomEasyEquipMenuEntrySubPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_menu_easy_equip_presenter.VehicleMenuModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:56Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
