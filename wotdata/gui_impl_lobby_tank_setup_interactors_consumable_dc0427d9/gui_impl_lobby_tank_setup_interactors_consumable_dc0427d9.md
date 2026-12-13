# gui.impl.lobby.tank_setup.interactors.consumable runtime API

- Module: gui.impl.lobby.tank_setup.interactors.consumable
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:51Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.interactors.consumable

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ActionsFactory", 
    "BaseAutoRenewal", 
    "BaseConsumableInteractor", 
    "BaseEquipmentInteractor", 
    "BaseSetupModel", 
    "ConsumableAutoRenewal", 
    "ConsumableInteractor", 
    "TankSetupConstants", 
    "VehicleAutoEquipProcessor", 
    "adisp_process", 
    "await_callback", 
    "decorators", 
    "shop", 
    "typing", 
    "wg_async"
  ]
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_value", 
    "_vehicle", 
    "changeValue", 
    "getLocalValue", 
    "getValue", 
    "processVehicleAutoRenewal", 
    "setLocalValue", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.changeValue

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.getLocalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.setLocalValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getSetupLayout"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_installedIndices", 
    "_playerLayout", 
    "_resetInstalledIndices", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "buyMore", 
    "changeSlotItem", 
    "getPlayerLayout", 
    "revertSlot", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor._resetInstalledIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor._resetPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.changeSlotItem

- Kind: method
- Signature: (self, slotID, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.revertSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel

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

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getValue", 
    "processVehicleAutoRenewal"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
  ]
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants"
}

### gui.impl.lobby.tank_setup.interactors.consumable.VehicleAutoEquipProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.consumable.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.consumable.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.consumable.wg_async

- Kind: function
- Signature: (func)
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

- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.changeValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor._resetInstalledIndices (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.VehicleAutoEquipProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.consumable — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.consumable — IMPORTS → gui.shop (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.consumable — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:51Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 54 relationships.
