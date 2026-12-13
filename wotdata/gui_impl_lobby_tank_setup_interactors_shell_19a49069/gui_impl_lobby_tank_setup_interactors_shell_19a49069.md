# gui.impl.lobby.tank_setup.interactors.shell runtime API

- Module: gui.impl.lobby.tank_setup.interactors.shell
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:51Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.interactors.shell

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ActionsFactory", 
    "AsyncReturn", 
    "BaseAutoRenewal", 
    "BaseInteractor", 
    "BaseSetupModel", 
    "BuyAndExchangeStateEnum", 
    "ShellAutoRenewal", 
    "ShellInteractor", 
    "TankSetupConstants", 
    "VehicleAutoLoadProcessor", 
    "ZERO_MONEY", 
    "_hasChanged", 
    "adisp", 
    "await_callback", 
    "decorators", 
    "getVehicleShellsLayoutPrice", 
    "izip", 
    "showExitFromShellsDialog", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.tank_setup.interactors.shell.AsyncReturn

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

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal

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

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.changeValue

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.getLocalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.setLocalValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor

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

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor._BaseInteractor__createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.applyAutoRenewal

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.applyQuit

- Kind: method
- Signature: (self, callback, skipApplyAutoRenewal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.confirm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getInteractingItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.hasItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.isPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.itemUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onAcceptComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onRevert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onSlotAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.showExitConfirmDialog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.updateFrom

- Kind: method
- Signature: (self, vehicle, onlyInstalled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel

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

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.shell.BuyAndExchangeStateEnum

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

### gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal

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

### gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_createAutoRenewal", 
    "_playerLayout", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "applyQuit", 
    "changeShell", 
    "changeSlotsOrderByIntCD", 
    "confirm", 
    "getChangedList", 
    "getCurrentLayout", 
    "getCurrentShellSlotID", 
    "getInstalledLayout", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "isPlayerLayout", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor._resetPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.changeShell

- Kind: method
- Signature: (self, intCD, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.changeSlotsOrderByIntCD

- Kind: method
- Signature: (self, newShellIntCDsOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getCurrentShellSlotID

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.isPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

### gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants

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

### gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants"
}

### gui.impl.lobby.tank_setup.interactors.shell.VehicleAutoLoadProcessor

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

### gui.impl.lobby.tank_setup.interactors.shell._hasChanged

- Kind: function
- Signature: (leftLayout, rightLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.shell.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.shell.getVehicleShellsLayoutPrice

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.shell.izip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.interactors.shell.showExitFromShellsDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.shell.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.interactors.shell.wg_await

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

- gui.impl.lobby.tank_setup.interactors.shell.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.changeValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor._BaseInteractor__createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.applyAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getInteractingItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.itemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onRevert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.hasItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.changeShell (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.changeSlotsOrderByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getCurrentShellSlotID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.VehicleAutoLoadProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.izip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell — IMPORTS → adisp (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.shell — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.shell — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:51Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 84 relationships.
