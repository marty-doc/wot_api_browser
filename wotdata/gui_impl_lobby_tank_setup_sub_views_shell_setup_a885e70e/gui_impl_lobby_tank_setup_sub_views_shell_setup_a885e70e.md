# gui.impl.lobby.tank_setup.sub_views.shell_setup runtime API

- Module: gui.impl.lobby.tank_setup.sub_views.shell_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:54Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.sub_views.shell_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseSetupModel", 
    "DealBaseSetupSubView", 
    "ShellDealPanel", 
    "ShellSetupSubView", 
    "ShellTabsController", 
    "getShellsLoadSize", 
    "partial", 
    "showModuleInfo", 
    "sound_helpers"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel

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

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView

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

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onAutoRenewalChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onDealCancelled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onDealConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._updateDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ShellSetupSubView__onItemsSyncCompleted", 
    "_ShellSetupSubView__onShellUpdate", 
    "_ShellSetupSubView__onShowItemInfo", 
    "_ShellSetupSubView__onSwapSlots", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "_getDealPanel", 
    "_removeListeners", 
    "_updateSlots", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onItemsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onShellUpdate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateDefault", 
    "getDefaultTab"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController._updateDefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.getShellsLoadSize

- Kind: function
- Signature: (gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.partial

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

### gui.impl.lobby.tank_setup.sub_views.shell_setup.showModuleInfo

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

- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onItemsSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onShellUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController._updateDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup — IMPORTS → gui.shared.sound_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:54Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 43 relationships.
