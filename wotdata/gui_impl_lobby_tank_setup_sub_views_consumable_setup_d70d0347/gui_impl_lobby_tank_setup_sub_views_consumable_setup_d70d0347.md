# gui.impl.lobby.tank_setup.sub_views.consumable_setup runtime API

- Module: gui.impl.lobby.tank_setup.sub_views.consumable_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:53Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.sub_views.consumable_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseEquipmentSetupSubView", 
    "BaseSetupModel", 
    "ConsumableSetupSubView", 
    "ConsumableTabsController"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView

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

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onSelectItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._selectItem

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._swapSlots

- Kind: method
- Signature: (self, currentSlotID, slotID, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel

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

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumableSetupSubView__onAdd", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "revertItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._ConsumableSetupSubView__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView.revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateDefault", 
    "getDefaultTab", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController._updateDefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController"
}

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._ConsumableSetupSubView__onAdd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController._updateDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:53Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
