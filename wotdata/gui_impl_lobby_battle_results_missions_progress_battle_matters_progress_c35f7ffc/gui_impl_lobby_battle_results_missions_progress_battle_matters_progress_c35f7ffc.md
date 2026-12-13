# gui.impl.lobby.battle_results.missions_progress.battle_matters_progress runtime API

- Module: gui.impl.lobby.battle_results.missions_progress.battle_matters_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:54:14Z
- Symbols: 204
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "BattleMattersProgressModel", 
    "BattleMattersProgressPresenter", 
    "IBattleMattersController", 
    "IEventsCache", 
    "IProgressionCategoryPresenter", 
    "ISettingsCore", 
    "QuestViewModel", 
    "R", 
    "State", 
    "ViewComponent", 
    "absolute_import", 
    "battleMattersSortKey", 
    "bonusesSortKey", 
    "dependency", 
    "getBattleMattersBonusPacker", 
    "getBattleResults", 
    "packMissionsBonusModelAndTooltipData", 
    "showBattleMatters", 
    "typing"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getBattleMatters", 
    "getBattleMattersType", 
    "getNavigationEnabled", 
    "onNavigate", 
    "setBattleMatters", 
    "setNavigationEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.getBattleMatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.getBattleMattersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.getNavigationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.setBattleMatters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.setNavigationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_BattleMattersProgressPresenter__battleMattersController", 
    "_BattleMattersProgressPresenter__createQuestModel", 
    "_BattleMattersProgressPresenter__eventsCache", 
    "_BattleMattersProgressPresenter__onNavigate", 
    "_BattleMattersProgressPresenter__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getTooltipData", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._BattleMattersProgressPresenter__createQuestModel

- Kind: method
- Signature: (self, quest, pCur, pPrev, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._BattleMattersProgressPresenter__onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController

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

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "getCondition", 
    "getCurrentProgress", 
    "getDescription", 
    "getHasAnimation", 
    "getHasManualPage", 
    "getLastSeenProgress", 
    "getMaxProgress", 
    "getNumber", 
    "getRewards", 
    "getRewardsType", 
    "getState", 
    "getTitle", 
    "setCondition", 
    "setCurrentProgress", 
    "setDescription", 
    "setHasAnimation", 
    "setHasManualPage", 
    "setLastSeenProgress", 
    "setMaxProgress", 
    "setNumber", 
    "setRewards", 
    "setState", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getHasAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getHasManualPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getLastSeenProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getMaxProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setCondition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setHasAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setHasManualPage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setLastSeenProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setMaxProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DONE", 
    "INPROGRESS", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.battleMattersSortKey

- Kind: function
- Signature: (rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.bonusesSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.getBattleMattersBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.getBattleResults

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.packMissionsBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.showBattleMatters

- Kind: function
- Signature: ()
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

- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.getBattleMatters (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.getBattleMattersType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.getNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.setBattleMatters (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel.setNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._BattleMattersProgressPresenter__createQuestModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._BattleMattersProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.BattleMattersProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getCondition (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getHasAnimation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getHasManualPage (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getLastSeenProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getNumber (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setCondition (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setHasAnimation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setHasManualPage (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setLastSeenProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setNumber (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.QuestViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.State — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.battle_matters_progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:14Z | runtime_introspection | Read-only REPL inventory: 204 symbols and 200 relationships.
