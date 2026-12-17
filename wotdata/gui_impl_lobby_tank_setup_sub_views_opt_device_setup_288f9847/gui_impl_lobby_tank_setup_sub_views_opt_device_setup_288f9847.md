# gui.impl.lobby.tank_setup.sub_views.opt_device_setup runtime API

- Module: gui.impl.lobby.tank_setup.sub_views.opt_device_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:50Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseEquipmentSetupSubView", 
    "BaseSetupModel", 
    "OptDeviceIntroductionController", 
    "OptDeviceSelectedFilters", 
    "OptDeviceSetupSubView", 
    "OptDeviceTabs", 
    "OptDeviceTabsController", 
    "getOptDeviceTabByItem", 
    "partial", 
    "showDeconstructionDeviceWindow", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BaseEquipmentSetupSubView__confirmDialogInShowing", 
    "_BaseEquipmentSetupSubView__gui", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_onRevertItem", 
    "_onSelectItem", 
    "_onShowItemInfo", 
    "_onSwapSlots", 
    "_selectItem", 
    "_swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onSelectItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._selectItem

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._swapSlots

- Kind: method
- Signature: (self, currentSlotID, slotID, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currentSlotID", 
      "slotID", 
      "actionType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel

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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DELUXE_INTRO", 
    "INTRO_BY_TAB", 
    "MODERNIZED_INTRO", 
    "SETTINGS", 
    "TROPHY_INTRO", 
    "getIntroduction", 
    "itemsCache", 
    "setIntroductionValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController.getIntroduction

- Kind: method
- Signature: (cls, tabName, hasItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tabName", 
      "hasItems"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController.setIntroductionValue

- Kind: method
- Signature: (cls, introName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "introName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FIREPOWER", 
    "MOBILITY", 
    "STEALTH", 
    "SURVIVABILITY", 
    "_OptDeviceSelectedFilters__firepowerFilter", 
    "_OptDeviceSelectedFilters__mobilityFilter", 
    "_OptDeviceSelectedFilters__stealthFilter", 
    "_OptDeviceSelectedFilters__survivabilityFilter", 
    "changeFilter"
  ], 
  "bases": [
    "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__firepowerFilter

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__mobilityFilter

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__stealthFilter

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__survivabilityFilter

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters.changeFilter

- Kind: method
- Signature: (self, filterName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterName", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_OptDeviceSetupSubView__onDemountItem", 
    "_OptDeviceSetupSubView__onUpgradeItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createFilter", 
    "_createTabsController", 
    "_introductionUpdate", 
    "_onDeconstructed", 
    "_onGetMoreCurrency", 
    "_onIntroPassed", 
    "_removeListeners", 
    "_selectItem", 
    "_setTab", 
    "_updateItemByFilter", 
    "_updateSlots", 
    "_updateTabs", 
    "revertItem", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._OptDeviceSetupSubView__onDemountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._OptDeviceSetupSubView__onUpgradeItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._createFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._introductionUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "forceUpdateTabs"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onDeconstructed

- Kind: method
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deconstructedItemsOnVehicle", 
      "upgradItemPair"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onIntroPassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._selectItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._setTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateItemByFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotID", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED", 
    "SIMPLE", 
    "TROPHY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OptDeviceTabsController__updateSpecial", 
    "_getAllProviders", 
    "_updateDeluxe", 
    "_updateModernized", 
    "_updateSimple", 
    "_updateTrophy", 
    "getDefaultTab", 
    "getTabCurrency", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._OptDeviceTabsController__updateSpecial

- Kind: method
- Signature: (self, viewModel, tabName, isFirst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewModel", 
      "tabName", 
      "isFirst"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateDeluxe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateModernized

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateSimple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateTrophy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.getTabCurrency

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.getOptDeviceTabByItem

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.showDeconstructionDeviceWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController.getIntroduction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController.setIntroductionValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__firepowerFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__mobilityFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__stealthFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__survivabilityFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters.changeFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters — INHERITS → gui.impl.auxiliary.selected_filters.BaseSelectedFilters (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._OptDeviceSetupSubView__onDemountItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._OptDeviceSetupSubView__onUpgradeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._createFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._introductionUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onDeconstructed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onIntroPassed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._setTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateItemByFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._OptDeviceTabsController__updateSpecial (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateDeluxe (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateModernized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateSimple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateTrophy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.getTabCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.partial — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:50Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 62 relationships.
