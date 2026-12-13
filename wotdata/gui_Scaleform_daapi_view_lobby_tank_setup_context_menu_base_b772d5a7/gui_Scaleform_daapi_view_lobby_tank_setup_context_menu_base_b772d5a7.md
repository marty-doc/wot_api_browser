# gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base runtime API

- Module: gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:01Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseItemContextMenu", 
    "BaseSetupModel", 
    "BaseSlotContextMenu", 
    "BaseTankSetupContextMenu", 
    "CMLabel", 
    "CM_BUY_COLOR", 
    "ContextMenu", 
    "FIRST_SLOT", 
    "IGuiLoader", 
    "IItemsCache", 
    "ITankSetupCMHandler", 
    "NONE_ID", 
    "SECOND_SLOT", 
    "THIRD_SLOT", 
    "TankSetupCMLabel", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._sendPutOnSlotAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isItemInInventory", 
    "_isItemInOtherLayout", 
    "_isVisible", 
    "_sendPutOnSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isItemInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isItemInOtherLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._sendPutOnSlotAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getCopyVehicle", 
    "_getEmitterView", 
    "_getItem", 
    "_getOptionCustomData", 
    "_getVehicle", 
    "_getVehicleItems", 
    "_gui", 
    "_initFlashValues", 
    "_isInstalledInCurrentLayout", 
    "_isVisible", 
    "_itemsCache", 
    "_sendLastSlotAction", 
    "_sendSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getCopyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getEmitterView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._isInstalledInCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._sendLastSlotAction

- Kind: method
- Signature: (self, setupName, actionType, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._sendSlotAction

- Kind: method
- Signature: (self, actionType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.CMLabel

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.CM_BUY_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._makeOption

- Kind: method
- Signature: (self, label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.FIRST_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.NONE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.SECOND_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.THIRD_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.TankSetupCMLabel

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isItemInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isItemInOtherLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getCopyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getEmitterView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._isInstalledInCurrentLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._sendLastSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._sendSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.CMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.getSelectedSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.getVehicleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.sendSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.setLastSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.TankSetupCMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:01Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 70 relationships.
