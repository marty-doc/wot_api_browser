# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:26Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "CompareEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "IPrbListener", 
    "IVehicleComparisonBasket", 
    "VehicleMenuModel", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentVehicle"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CompareEntrySubPresenter__cmpBasket", 
    "_CompareEntrySubPresenter__handleCompare", 
    "_CompareEntrySubPresenter__onCameraEnabledChange", 
    "_CompareEntrySubPresenter__onCmpBasketChange", 
    "_CompareEntrySubPresenter__onPrbEntitySwitched", 
    "_CompareEntrySubPresenter__onVehCmpBasketStateChanged", 
    "_getEvents", 
    "_getListeners", 
    "_getState", 
    "onNavigate"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__handleCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onCameraEnabledChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onCmpBasketChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onPrbEntitySwitched

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onVehCmpBasketStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__handleCompare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onCmpBasketChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onVehCmpBasketStateChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:26Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 50 relationships.
