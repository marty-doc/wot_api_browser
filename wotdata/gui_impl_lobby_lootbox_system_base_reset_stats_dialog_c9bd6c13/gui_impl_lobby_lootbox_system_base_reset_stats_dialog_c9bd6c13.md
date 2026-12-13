# gui.impl.lobby.lootbox_system.base.reset_stats_dialog runtime API

- Module: gui.impl.lobby.lootbox_system.base.reset_stats_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:27Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ButtonType", 
    "CLOSE_DIALOG_ACTIONS", 
    "DialogButtons", 
    "Dict", 
    "FullScreenDialogBaseView", 
    "ILootBoxSystemController", 
    "MonoButtonTemplate", 
    "MonoDialogTemplateViewModel", 
    "R", 
    "ResetStatsDialog", 
    "ViewSettings", 
    "backport", 
    "dependency", 
    "getTextResource"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM", 
    "PRIMARY", 
    "SECONDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getViewModel", 
    "_viewModel", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate._getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_CANCEL", 
    "ACTION_CLOSE", 
    "ACTION_CONFIRM", 
    "ACTION_ESCAPE", 
    "ACTION_SECONDARY", 
    "ACTION_SPACE", 
    "_initialize", 
    "getBackgroundImage", 
    "getButtons", 
    "getButtonsType", 
    "getContent", 
    "getContentType", 
    "getDimmerAlpha", 
    "getResources", 
    "getResourcesType", 
    "onAction", 
    "setBackgroundImage", 
    "setButtons", 
    "setContent", 
    "setDimmerAlpha", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getButtonsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getDimmerAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setButtons

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setContent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setDimmerAlpha

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_ResetStatsDialog__isEventAvailable", 
    "_ResetStatsDialog__lootBoxes", 
    "_ResetStatsDialog__onAvailabilityChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_buildResourcesParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._ResetStatsDialog__isEventAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._ResetStatsDialog__onAvailabilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._addButton

- Kind: method
- Signature: (self, monoButton)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._buildButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._buildResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._dumpResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings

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

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate._getViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getButtons (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getButtonsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getContentType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getResources (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getResourcesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setButtons (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setResources (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._ResetStatsDialog__isEventAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._ResetStatsDialog__onAvailabilityChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._addButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._buildButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._dumpResourcesParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._onAction (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._setButtons (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:27Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 75 relationships.
