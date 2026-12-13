# gui.impl.lobby.tank_setup.sub_views.base_equipment_setup runtime API

- Module: gui.impl.lobby.tank_setup.sub_views.base_equipment_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:52Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseEquipmentSetupSubView", 
    "BaseSetupModel", 
    "DealBaseSetupSubView", 
    "IGuiLoader", 
    "R", 
    "dependency", 
    "partial", 
    "showModuleInfo"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onSelectItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._selectItem

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._swapSlots

- Kind: method
- Signature: (self, currentSlotID, slotID, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_getDealPanel", 
    "_onAutoRenewalChanged", 
    "_onDealCancelled", 
    "_onDealConfirmed", 
    "_removeListeners", 
    "_updateDealPanel", 
    "canQuit", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onAutoRenewalChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onDealCancelled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onDealConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._updateDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.showModuleInfo

- Kind: function
- Signature: (itemCD, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:52Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
