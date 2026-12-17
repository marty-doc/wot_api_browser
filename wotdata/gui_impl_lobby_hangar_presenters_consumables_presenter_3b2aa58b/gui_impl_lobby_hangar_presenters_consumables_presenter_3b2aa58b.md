# gui.impl.lobby.hangar.presenters.consumables_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.consumables_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:08Z
- Symbols: 112
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.consumables_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseSetupModel", 
    "BaseVehSectionContext", 
    "ConsumableDeviceProvider", 
    "ConsumableInteractor", 
    "ConsumableTabs", 
    "ConsumablesModel", 
    "ConsumablesPresenter", 
    "Currency", 
    "GUI_ITEM_TYPE", 
    "IWalletController", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "SoundGroups", 
    "TankSetupConstants", 
    "TankSetupSoundEvents", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseVehSectionContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BaseVehSectionContext__slotID", 
    "slotID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.BaseVehSectionContext.slotID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.BaseVehSectionContext"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ConsumableDeviceProvider__fillDescription", 
    "_fillHighlights", 
    "_getEquipment", 
    "_getItemCriteria", 
    "_getItemTypeID", 
    "_mayInstall", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._fillHighlights

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._getEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._getItemTypeID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ConsumableInteractor__installedIndices", 
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor", 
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

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "onlyInstalled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "DEFAULT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getAutoloadEnabled", 
    "getConsumables", 
    "getConsumablesType", 
    "getHasChanges", 
    "setAutoloadEnabled", 
    "setConsumables", 
    "setHasChanges"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.getAutoloadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.getConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.getConsumablesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.getHasChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.setAutoloadEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.setConsumables

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.setHasChanges

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/consumables/consumables_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumablesPresenter__onAdd", 
    "_ConsumablesPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._ConsumablesPresenter__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "setInteractingItem", 
    "updateDataProviderItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider.setInteractingItem

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider.updateDataProviderItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_LoadoutPresenterBase__clearInteractor", 
    "_LoadoutPresenterBase__confirmDialogInShowing", 
    "_LoadoutPresenterBase__gui", 
    "_LoadoutPresenterBase__itemsCache", 
    "_LoadoutPresenterBase__loadoutController", 
    "_LoadoutPresenterBase__onAcceptComplete", 
    "_LoadoutPresenterBase__onApply", 
    "_LoadoutPresenterBase__onAutoRenewalChanged", 
    "_LoadoutPresenterBase__onCacheResync", 
    "_LoadoutPresenterBase__onDealCancelled", 
    "_LoadoutPresenterBase__onDealConfirmed", 
    "_LoadoutPresenterBase__onItemUpdated", 
    "_LoadoutPresenterBase__onResetItem", 
    "_LoadoutPresenterBase__onSelectItem", 
    "_LoadoutPresenterBase__onSettingsApplied", 
    "_LoadoutPresenterBase__onShowItemInfo", 
    "_LoadoutPresenterBase__onSpecializationSelect", 
    "_LoadoutPresenterBase__onUpdateFromItem", 
    "_LoadoutPresenterBase__settingsCore", 
    "_LoadoutPresenterBase__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_finalize", 
    "_getCallbacks", 
    "_getDealPanel", 
    "_getEvents", 
    "_interactor", 
    "_onCurrencyUpdate", 
    "_onDragAndDropSlots", 
    "_onLoading", 
    "_onRevert", 
    "_onRevertItem", 
    "_onSlotAction", 
    "_onSlotSelected", 
    "_onSwapSlots", 
    "_revertItem", 
    "_selectItem", 
    "_swapSlots", 
    "_updateDealPanel", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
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

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "skipDialog"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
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

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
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

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onCurrencyUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onDragAndDropSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onRevert

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onSlotSelected

- Kind: method
- Signature: (self, slotIndex, sectionName, sectionSwitched)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "sectionName", 
      "sectionSwitched"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._selectItem

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._swapSlots

- Kind: method
- Signature: (self, leftID, rightID, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID", 
      "actionType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._updateDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._updateInteractor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.consumables_presenter.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.consumables_presenter.TankSetupSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseVehSectionContext — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.BaseVehSectionContext.slotID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.BaseVehSectionContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._getEquipment (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumableTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.getAutoloadEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.getConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.getConsumablesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.getHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.setAutoloadEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.setConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel.setHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesModel — INHERITS → gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._ConsumablesPresenter__onAdd (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutEntityProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase._interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.LoadoutPresenterBase — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.consumables_presenter.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.consumables_presenter.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter.TankSetupSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.consumables_presenter — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.consumables_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.consumables_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:08Z | runtime_introspection | Read-only REPL inventory: 112 symbols and 115 relationships.
