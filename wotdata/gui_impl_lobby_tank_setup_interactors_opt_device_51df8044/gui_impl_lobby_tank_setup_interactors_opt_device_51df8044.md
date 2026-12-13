# gui.impl.lobby.tank_setup.interactors.opt_device runtime API

- Module: gui.impl.lobby.tank_setup.interactors.opt_device
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:51Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.interactors.opt_device

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ActionsFactory", 
    "AsyncReturn", 
    "BaseInteractor", 
    "BaseOptDeviceInteractor", 
    "BaseSetupModel", 
    "BuyAndExchangeStateEnum", 
    "NONE_ID", 
    "OptDeviceInteractor", 
    "TankSetupConstants", 
    "adisp", 
    "await_callback", 
    "showTankSetupExitConfirmDialog", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.tank_setup.interactors.opt_device.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_BaseInteractor__autoRenewal", 
    "_BaseInteractor__createAutoRenewal", 
    "_createAutoRenewal", 
    "_item", 
    "_itemsCache", 
    "affectsTTC", 
    "applyAutoRenewal", 
    "applyQuit", 
    "clear", 
    "confirm", 
    "getAutoRenewal", 
    "getChangedList", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getInteractingItem", 
    "getItem", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "hasItem", 
    "isPlayerLayout", 
    "itemUpdated", 
    "onAcceptComplete", 
    "onRevert", 
    "onSlotAction", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "updateFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor._BaseInteractor__createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.applyAutoRenewal

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.applyQuit

- Kind: method
- Signature: (self, callback, skipApplyAutoRenewal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.confirm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getInteractingItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.hasItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.isPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.itemUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onAcceptComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onRevert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onSlotAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.showExitConfirmDialog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.updateFrom

- Kind: method
- Signature: (self, vehicle, onlyInstalled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "affectsTTC", 
    "getCurrentCategories", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getSetupLayout"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getCurrentCategories

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel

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

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.BuyAndExchangeStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.interactors.opt_device.NONE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptDeviceInteractor__canInstall", 
    "changeSlotItem", 
    "confirm", 
    "deconstructProcess", 
    "demountItem", 
    "demountProcess", 
    "getVehicleAfterInstall", 
    "revert", 
    "setItemInCurrentLayout", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateAmmunitionPanelChangedItems", 
    "updateFrom", 
    "upgradeModule"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor._OptDeviceInteractor__canInstall

- Kind: method
- Signature: (self, item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.changeSlotItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.deconstructProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.demountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.demountProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.setItemInCurrentLayout

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.updateAmmunitionPanelChangedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.upgradeModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants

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

### gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants"
}

### gui.impl.lobby.tank_setup.interactors.opt_device.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.opt_device.showTankSetupExitConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.opt_device.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.opt_device.wg_await

- Kind: function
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

- gui.impl.lobby.tank_setup.interactors.opt_device.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor._BaseInteractor__createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.applyAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getInteractingItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.itemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onRevert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.hasItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getCurrentCategories (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor._OptDeviceInteractor__canInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.deconstructProcess (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.demountItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.demountProcess (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.setItemInCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.updateAmmunitionPanelChangedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.upgradeModule (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device — IMPORTS → adisp (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.opt_device — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.opt_device — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:51Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 71 relationships.
