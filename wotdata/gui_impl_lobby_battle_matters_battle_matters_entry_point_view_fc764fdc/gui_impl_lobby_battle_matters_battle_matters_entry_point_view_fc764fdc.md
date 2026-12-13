# gui.impl.lobby.battle_matters.battle_matters_entry_point_view runtime API

- Module: gui.impl.lobby.battle_matters.battle_matters_entry_point_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:03Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleMattersEntryPointView", 
    "BattleMattersEntryPointViewModel", 
    "BattleMattersEntryTooltipView", 
    "IBattleMattersController", 
    "IEventsCache", 
    "R", 
    "State", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "showBattleMatters", 
    "typing"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleMattersEntryPointView__battleMattersController", 
    "_BattleMattersEntryPointView__eventsCache", 
    "_BattleMattersEntryPointView__onClick", 
    "_BattleMattersEntryPointView__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._BattleMattersEntryPointView__onClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._BattleMattersEntryPointView__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getIsCompleted", 
    "getMaxProgress", 
    "getQuestNumber", 
    "getState", 
    "onClick", 
    "setCurrentProgress", 
    "setIsCompleted", 
    "setMaxProgress", 
    "setQuestNumber", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getMaxProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getQuestNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setMaxProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setQuestNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleMattersEntryTooltipView__battleMattersController", 
    "_BattleMattersEntryTooltipView__getBonusBacker", 
    "_BattleMattersEntryTooltipView__itemsCache", 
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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView._BattleMattersEntryTooltipView__getBonusBacker

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ERROR", 
    "HASTOKEN", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.showBattleMatters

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

- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getIsCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getQuestNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setIsCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setQuestNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._BattleMattersEntryPointView__onClick (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._BattleMattersEntryPointView__update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView._BattleMattersEntryTooltipView__getBonusBacker (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.State — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:56Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 147 relationships.
