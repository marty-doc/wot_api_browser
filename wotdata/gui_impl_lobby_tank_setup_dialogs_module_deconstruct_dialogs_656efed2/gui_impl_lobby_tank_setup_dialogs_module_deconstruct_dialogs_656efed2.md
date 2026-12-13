# gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:03:20Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "CachedBlur", 
    "ConfirmActionsWithEquipmentDialogModel", 
    "DeconstructDialogView", 
    "DeconstructDialogWindow", 
    "DialogType", 
    "IItemsCache", 
    "MAX_ITEMS_FOR_OPERATION", 
    "ModuleDeconstruct", 
    "R", 
    "SystemMessages", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_logger", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "initBalance", 
    "initItemInfo", 
    "logging"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "detailsDevice", 
    "detailsPriceBlock", 
    "getAlertText", 
    "getBalance", 
    "getBalanceType", 
    "getDetailsDeviceType", 
    "getDetailsPriceBlockType", 
    "getDialogType", 
    "onClose", 
    "onDeconstruct", 
    "setAlertText", 
    "setBalance", 
    "setDialogType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.detailsDevice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.detailsPriceBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getAlertText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getBalanceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getDetailsDeviceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getDetailsPriceBlockType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getDialogType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.setAlertText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.setBalance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.setDialogType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_DeconstructDialogView__addListeners", 
    "_DeconstructDialogView__currency", 
    "_DeconstructDialogView__device", 
    "_DeconstructDialogView__itemsCache", 
    "_DeconstructDialogView__onClose", 
    "_DeconstructDialogView__onDeconstruct", 
    "_DeconstructDialogView__onMoneyUpdated", 
    "_DeconstructDialogView__removeListeners", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__onClose

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__onDeconstruct

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_DeconstructDialogWindow__blur", 
    "_finalize"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogWindow"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DialogType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DECONSTRUCTFROMSLOTS", 
    "DECONSTRUCTFROMSTORAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache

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

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.MAX_ITEMS_FOR_OPERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ModuleDeconstruct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleSeller"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ModuleDeconstruct._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ModuleDeconstruct"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.initBalance

- Kind: function
- Signature: (balanceArray, currencies, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.initItemInfo

- Kind: function
- Signature: (viewModel, device, currency)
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

- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getAlertText (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getBalance (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getBalanceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getDetailsDeviceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getDetailsPriceBlockType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.getDialogType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.setAlertText (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.setBalance (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.setDialogType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.detailsDevice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel.detailsPriceBlock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ConfirmActionsWithEquipmentDialogModel — INHERITS → gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__onDeconstruct (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._DeconstructDialogView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogWindow — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DeconstructDialogWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.DialogType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ModuleDeconstruct — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ModuleDeconstruct._successHandler (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ModuleDeconstruct — INHERITS → gui.shared.gui_items.processors.module.ModuleSeller (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.module_deconstruct_dialogs — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:03:20Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 104 relationships.
