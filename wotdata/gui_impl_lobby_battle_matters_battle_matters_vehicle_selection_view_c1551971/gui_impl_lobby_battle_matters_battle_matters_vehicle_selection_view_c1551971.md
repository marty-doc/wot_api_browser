# gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view runtime API

- Module: gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:26Z
- Symbols: 169
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BattleMattersFilterPopoverView", 
    "BattleMattersSelectableRewardManager", 
    "BattleMattersVehicleSelectionView", 
    "BattleMattersVehicleSelectionViewModel", 
    "BattleMattersVehiclesBonusUIPacker", 
    "GUI_NATIONS", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IBattleMattersController", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "NONE_INDEX", 
    "OrderedDict", 
    "R", 
    "VEHICLE_TYPES_ORDER", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "_NATIONS_KEY_NAME", 
    "_TYPES_KEY_NAME", 
    "_TYPES_ORDER", 
    "_onDialogConfirm", 
    "_showAwardView", 
    "_sortByName", 
    "_sortByNation", 
    "_sortByType", 
    "_sortVehicles", 
    "absolute_import", 
    "dependency", 
    "first", 
    "iteritems", 
    "itervalues", 
    "partial", 
    "showBattleMatters", 
    "showBattleMattersMainView", 
    "showBonusDelayedConfirmationDialog", 
    "showDelayedReward", 
    "showHangar", 
    "showOfferGiftVehiclePreview", 
    "viewitems"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleMattersFilterPopoverView__filters", 
    "_BattleMattersFilterPopoverView__updateCallback", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_changeVMValue", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "_updateFilter", 
    "onToggleFilter", 
    "updateFilterFromOutside", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._changeVMValue

- Kind: method
- Signature: (self, vm, valuesDict, valueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vm", 
      "valuesDict", 
      "valueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._updateFilter

- Kind: method
- Signature: (self, changes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.onToggleFilter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.updateFilterFromOutside

- Kind: method
- Signature: (self, changes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SINGLE_GIFT_PROCESSOR", 
    "_battleMattersController", 
    "getBonusOffer", 
    "getTabTooltipData", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BattleMattersVehicleSelectionView__filterPopover", 
    "_BattleMattersVehicleSelectionView__filters", 
    "_BattleMattersVehicleSelectionView__getIdByCD", 
    "_BattleMattersVehicleSelectionView__isFilterEmpty", 
    "_BattleMattersVehicleSelectionView__nationFit", 
    "_BattleMattersVehicleSelectionView__resetFilters", 
    "_BattleMattersVehicleSelectionView__savedCD", 
    "_BattleMattersVehicleSelectionView__selectableBonus", 
    "_BattleMattersVehicleSelectionView__typeFit", 
    "_BattleMattersVehicleSelectionView__vehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battleMattersController", 
    "_comparisonBasket", 
    "_finalize", 
    "_getEvents", 
    "_itemsCache", 
    "_onLoading", 
    "_selectableBonusManager", 
    "_update", 
    "_updateVehicles", 
    "createPopOverContent", 
    "handleOnStateChanged", 
    "onCompareVehicle", 
    "onResetFilter", 
    "onShowVehicle", 
    "onUpdateFilter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__getIdByCD

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__isFilterEmpty

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__nationFit

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__resetFilters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "init"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__typeFit

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._updateVehicles

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.handleOnStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onCompareVehicle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onShowVehicle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onUpdateFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARG_VEHICLE_ID", 
    "_initialize", 
    "getEndDate", 
    "getTotalVehiclesCount", 
    "getVehicles", 
    "getVehiclesType", 
    "onCompareVehicle", 
    "onGoBack", 
    "onResetFilter", 
    "onShowVehicle", 
    "setEndDate", 
    "setTotalVehiclesCount", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_selection_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_selection_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_selection_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_selection_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_selection_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_selection_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setTotalVehiclesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_selection_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_selection_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "isRent", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.NONE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict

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
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._NATIONS_KEY_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._TYPES_KEY_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._onDialogConfirm

- Kind: function
- Signature: (result, bonus, giftID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "result", 
      "bonus", 
      "giftID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._showAwardView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByName

- Kind: function
- Signature: (vehicleTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTuple"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByNation

- Kind: function
- Signature: (vehicleTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTuple"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByType

- Kind: function
- Signature: (vehicleTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTuple"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortVehicles

- Kind: function
- Signature: (vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBattleMatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBattleMattersMainView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBonusDelayedConfirmationDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showDelayedReward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showOfferGiftVehiclePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "vehCD", 
      "offerID", 
      "giftID", 
      "confirmCallback", 
      "customCallbacks"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._changeVMValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._updateFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.onToggleFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.updateFilterFromOutside (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getTotalVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setTotalVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__getIdByCD (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__isFilterEmpty (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__nationFit (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__resetFilters (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__typeFit (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._updateVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.handleOnStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onCompareVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onResetFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onShowVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:26Z | runtime_introspection | Read-only REPL inventory: 169 symbols and 153 relationships.
