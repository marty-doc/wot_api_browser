# gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view runtime API

- Module: gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:57Z
- Symbols: 169
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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
  "attribute_count": 20, 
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._updateFilter

- Kind: method
- Signature: (self, changes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.onToggleFilter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.updateFilterFromOutside

- Kind: method
- Signature: (self, changes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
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
  "attribute_count": 7, 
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__isFilterEmpty

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__nationFit

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__resetFilters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__typeFit

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._updateVehicles

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.handleOnStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onCompareVehicle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onShowVehicle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onUpdateFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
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
  "attribute_count": 17, 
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setTotalVehiclesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache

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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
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

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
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
  "attribute_count": 33, 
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl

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

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings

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

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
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
  "attribute_count": 8, 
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
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._showAwardView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByName

- Kind: function
- Signature: (vehicleTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByNation

- Kind: function
- Signature: (vehicleTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByType

- Kind: function
- Signature: (vehicleTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortVehicles

- Kind: function
- Signature: (vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.partial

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

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBattleMatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBattleMattersMainView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBonusDelayedConfirmationDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showDelayedReward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showOfferGiftVehiclePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- 2026-12-12T22:53:57Z | runtime_introspection | Read-only REPL inventory: 169 symbols and 153 relationships.
