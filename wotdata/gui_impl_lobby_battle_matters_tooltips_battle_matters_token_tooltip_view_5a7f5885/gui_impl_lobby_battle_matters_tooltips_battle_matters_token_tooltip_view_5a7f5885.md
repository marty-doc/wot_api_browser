# gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view runtime API

- Module: gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:58Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleMattersTokenTooltipView", 
    "BattleMattersTokenTooltipViewModel", 
    "IBattleMattersController", 
    "IItemsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleMattersTokenTooltipView__battleMattersController", 
    "_BattleMattersTokenTooltipView__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getEndDate", 
    "setEndDate"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController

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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache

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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl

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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings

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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel.getEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel.setEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:58Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 78 relationships.
