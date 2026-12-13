# gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module runtime API

- Module: gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:03Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseItemContextMenu", 
    "BaseSetupModel", 
    "CMLabel", 
    "SequenceIDGenerator", 
    "TankSetupCMLabel", 
    "VehModuleItemContextMenu", 
    "absolute_import", 
    "option"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_sendPutOnSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._sendPutOnSlotAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.CMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.TankSetupCMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DEMOUNT", 
    "DEMOUNT_FROM_SETUP", 
    "DEMOUNT_FROM_SETUPS", 
    "DESTROY", 
    "PUT_ON_FIRST", 
    "PUT_ON_LIST", 
    "PUT_ON_SECOND", 
    "PUT_ON_THIRD", 
    "SELECT", 
    "TAKE_OFF", 
    "UNLOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehModuleItemContextMenu__sqGen", 
    "select", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.option

- Kind: function
- Signature: (order, label)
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

- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.CMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.TankSetupCMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:03Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 29 relationships.
