# gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog runtime API

- Module: gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:07Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AsyncReturn", 
    "FullScreenDialogView", 
    "IVehicleComparisonBasket", 
    "R", 
    "SelectSlotSpecCompareDialog", 
    "SelectSlotSpecCompareDialogMainContent", 
    "SelectSlotSpecCompareDialogModel", 
    "SelectSlotSpecDialogMainContent", 
    "SelectSlotSpecDialogSpecModel", 
    "SlotCategories", 
    "ViewSettings", 
    "Waiting", 
    "_SLOT_IS_NOT_SELECTED_IDX", 
    "dependency", 
    "showDialog", 
    "showSingleDialogWithResultData", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.AsyncReturn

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

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_FullScreenDialogView__createCurrencyTooltip", 
    "_FullScreenDialogView__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_itemsCache", 
    "_onAccept", 
    "_onAcceptClicked", 
    "_onCancel", 
    "_onCancelClicked", 
    "_onExitClicked", 
    "_onInventoryResync", 
    "_onLoading", 
    "_removeListeners", 
    "_setBaseParams", 
    "_setTitleArgs", 
    "_stats", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._FullScreenDialogView__createCurrencyTooltip

- Kind: method
- Signature: (self, event, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._FullScreenDialogView__setStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onCancelClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onExitClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._setBaseParams

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._setTitleArgs

- Kind: method
- Signature: (self, arrModel, frmtArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_SelectSlotSpecCompareDialog__mainContent", 
    "_SelectSlotSpecCompareDialog__serverSettingsChange", 
    "_SelectSlotSpecCompareDialog__vehicle", 
    "_SelectSlotSpecCompareDialog__vehicleComparisonBasket", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._SelectSlotSpecCompareDialog__serverSettingsChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "setAvailableSpecs"
  ], 
  "bases": [
    "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent.setAvailableSpecs

- Kind: method
- Signature: (self, model, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getMainContentType", 
    "mainContent"
  ], 
  "bases": [
    "gui.impl.gen.view_models.windows.full_screen_dialog_window_model.FullScreenDialogWindowModel"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel.getMainContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel.mainContent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_SelectSlotSpecDialogMainContent__setSelectedSpecIdx", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillSpecsModel", 
    "_slotIdx", 
    "_startIdx", 
    "_vehicle", 
    "getSelectedSlot", 
    "onLoading", 
    "setAvailableSpecs", 
    "setSlots"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent._SelectSlotSpecDialogMainContent__setSelectedSpecIdx

- Kind: method
- Signature: (self, model, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent._fillSpecsModel

- Kind: method
- Signature: (model, categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.getSelectedSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.setAvailableSpecs

- Kind: method
- Signature: (self, model, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.setSlots

- Kind: method
- Signature: (self, model, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "setId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.select_slot_spec_dialog_slot_model.SelectSlotSpecDialogSlotModel"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings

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

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting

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

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog._SLOT_IS_NOT_SELECTED_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.showDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.showSingleDialogWithResultData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.wg_await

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

- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._FullScreenDialogView__createCurrencyTooltip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._FullScreenDialogView__setStats (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._addListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onAccept (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onCancel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onCancelClicked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onExitClicked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._setBaseParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._setTitleArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent.setAvailableSpecs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent — INHERITS → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel.getMainContentType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel.mainContent (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel — INHERITS → gui.impl.gen.view_models.windows.full_screen_dialog_window_model.FullScreenDialogWindowModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._SelectSlotSpecCompareDialog__serverSettingsChange (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._onLoaded (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent._SelectSlotSpecDialogMainContent__setSelectedSpecIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent._fillSpecsModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.getSelectedSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.setAvailableSpecs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.setSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel.getId (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel.setId (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.select_slot_spec_dialog_slot_model.SelectSlotSpecDialogSlotModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:07Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 91 relationships.
