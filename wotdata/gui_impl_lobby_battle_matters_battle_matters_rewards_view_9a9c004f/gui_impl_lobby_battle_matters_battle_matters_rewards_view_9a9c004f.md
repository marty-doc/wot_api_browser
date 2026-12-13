# gui.impl.lobby.battle_matters.battle_matters_rewards_view runtime API

- Module: gui.impl.lobby.battle_matters.battle_matters_rewards_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:57Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.battle_matters_rewards_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BattleMattersRewardsView", 
    "BattleMattersRewardsViewModel", 
    "BattleMattersRewardsViewWindow", 
    "BattleMattersTokenTooltipView", 
    "CommonSoundSpaceSettings", 
    "IBattleMattersController", 
    "LobbyNotificationWindow", 
    "OrderedDict", 
    "R", 
    "RewardType", 
    "SequenceNumber", 
    "State", 
    "TankmenBonus", 
    "VehiclesBonus", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "_CLIENT_REWARD_IDX", 
    "_logger", 
    "absolute_import", 
    "battleMattersSortKey", 
    "blueprintsSortKey", 
    "bonusesSortKey", 
    "dependency", 
    "first", 
    "getBattleMattersBonusPacker", 
    "getMergedBonusesFromDicts", 
    "getNonQuestBonuses", 
    "iteritems", 
    "logging", 
    "packMissionsBonusModelAndTooltipData", 
    "selectVehicleInHangar", 
    "showBattleMatters", 
    "showDelayedReward", 
    "showHangar", 
    "typing"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BackportTooltipWindow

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_BattleMattersRewardsView__battleMattersController", 
    "_BattleMattersRewardsView__cds", 
    "_BattleMattersRewardsView__delayedReward", 
    "_BattleMattersRewardsView__fillIntermediate", 
    "_BattleMattersRewardsView__fillRegular", 
    "_BattleMattersRewardsView__fillVehicles", 
    "_BattleMattersRewardsView__getBackportTooltipData", 
    "_BattleMattersRewardsView__getBonuses", 
    "_BattleMattersRewardsView__getState", 
    "_BattleMattersRewardsView__intermediateQuestID", 
    "_BattleMattersRewardsView__intermediateRewards", 
    "_BattleMattersRewardsView__isPairQuest", 
    "_BattleMattersRewardsView__isWithDelayed", 
    "_BattleMattersRewardsView__processBlueprints", 
    "_BattleMattersRewardsView__processDelayedBonuses", 
    "_BattleMattersRewardsView__processVehicles", 
    "_BattleMattersRewardsView__questOrder", 
    "_BattleMattersRewardsView__regularQuestID", 
    "_BattleMattersRewardsView__regularRewards", 
    "_BattleMattersRewardsView__sequenceNumber", 
    "_BattleMattersRewardsView__tooltipData", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "onChooseVehicle", 
    "onClose", 
    "onNextTask", 
    "onShowVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillIntermediate

- Kind: method
- Signature: (self, model, bonuses, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillRegular

- Kind: method
- Signature: (self, model, bonuses, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillVehicles

- Kind: method
- Signature: (self, model, vehicles, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getBonuses

- Kind: method
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processBlueprints

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processDelayedBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onChooseVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onNextTask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onShowVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ARG_REWARD_INDEX", 
    "ARG_REWARD_TYPE", 
    "_initialize", 
    "getIntermediateRewards", 
    "getIntermediateRewardsType", 
    "getQuestNumber", 
    "getRegularRewards", 
    "getRegularRewardsType", 
    "getRewardViewsSequenceNumber", 
    "getState", 
    "getVehicles", 
    "getVehiclesType", 
    "onChooseVehicle", 
    "onClose", 
    "onNextTask", 
    "onShowVehicle", 
    "setIntermediateRewards", 
    "setQuestNumber", 
    "setRegularRewards", 
    "setRewardViewsSequenceNumber", 
    "setState", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getIntermediateRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getIntermediateRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getQuestNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRegularRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRegularRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRewardViewsSequenceNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setIntermediateRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setQuestNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setRegularRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setRewardViewsSequenceNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.RewardType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "INTERMEDIATE", 
    "REGULAR", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.SequenceNumber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "MIDDLE", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "FINAL", 
    "INTERMEDIATE", 
    "REGULAR", 
    "TOKEN", 
    "TOKENVEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_TankmanInfoRecord", 
    "_makeTmanInfoByDescr", 
    "formatValue", 
    "getCount", 
    "getIcon", 
    "getTankmenData", 
    "getTankmenDataForCrew", 
    "getTankmenGroups", 
    "getTooltipIcon"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus._makeTmanInfoByDescr

- Kind: method
- Signature: (cls, td)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenDataForCrew

- Kind: method
- Signature: (cls, vehCD, roleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.WindowFlags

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view._CLIENT_REWARD_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view._logger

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.battleMattersSortKey

- Kind: function
- Signature: (rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.blueprintsSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.bonusesSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.getBattleMattersBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.packMissionsBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.selectVehicleInHangar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.showBattleMatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.showDelayedReward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.showHangar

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

- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getIntermediateRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getIntermediateRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getQuestNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRegularRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRegularRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRewardViewsSequenceNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setIntermediateRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setQuestNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setRegularRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setRewardViewsSequenceNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillIntermediate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillRegular (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processBlueprints (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processDelayedBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onChooseVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onClose (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onNextTask (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onShowVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.RewardType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.SequenceNumber — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.State — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus._makeTmanInfoByDescr (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenData (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenDataForCrew (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenGroups (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.format (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:57Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 177 relationships.
