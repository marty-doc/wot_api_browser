# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:32Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "ExtendedMoney", 
    "FieldModificationEntrySubPresenter", 
    "IPrbListener", 
    "IVehiclePostProgressionController", 
    "VehicleMenuModel", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "needToShowCounter", 
    "showVehPostProgressionView", 
    "storeLastSeenStep"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FieldModificationEntrySubPresenter__onCameraEnabledChange", 
    "_FieldModificationEntrySubPresenter__onPrbEntitySwitched", 
    "_FieldModificationEntrySubPresenter__postProgressionCtrl", 
    "_FieldModificationEntrySubPresenter__updateLastSeenModification", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._FieldModificationEntrySubPresenter__onCameraEnabledChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/field_modification_entry_sub_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._FieldModificationEntrySubPresenter__onPrbEntitySwitched

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/field_modification_entry_sub_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._FieldModificationEntrySubPresenter__updateLastSeenModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/field_modification_entry_sub_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/field_modification_entry_sub_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/field_modification_entry_sub_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/field_modification_entry_sub_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/field_modification_entry_sub_presenter.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.getInvalidProgressions

- Kind: method
- Signature: (self, diff, existingIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "existingIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.isDisabledFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "settings", 
      "skipRentalIsOver"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.isExistsFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.processVehExtData

- Kind: method
- Signature: (self, vehType, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.g_currentVehicle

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.needToShowCounter

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.showVehPostProgressionView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.storeLastSeenStep

- Kind: function
- Signature: (vehicleIntCD, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleIntCD", 
      "stepID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 66, 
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

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.BaseMenuEntrySubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney.xp (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._FieldModificationEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._FieldModificationEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._FieldModificationEntrySubPresenter__updateLastSeenModification (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.FieldModificationEntrySubPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.IVehiclePostProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter.VehicleMenuModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:32Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 43 relationships.
