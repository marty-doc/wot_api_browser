# grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip runtime API

- Module: grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:38Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "EventBannerState", 
    "EventBannerTooltipView", 
    "GrinchBannerEntryPointModel", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "R", 
    "State", 
    "ViewImpl", 
    "ViewSettings", 
    "_BANNER_STATE_TO_TOOLTIP_STATE", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView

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
    "_bannerState", 
    "_grinchCtrl", 
    "_grinchProgressionCtrl", 
    "_isBattlesFinished", 
    "_isCompleted", 
    "_onLoading", 
    "_performanceRisk", 
    "_timerValue", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getDate", 
    "getEndDate", 
    "getFinishedLevelsCount", 
    "getMaxProgressionStep", 
    "getNextTimeEnable", 
    "getPerformanceRisk", 
    "getShowClaimableRewards", 
    "getState", 
    "setDate", 
    "setEndDate", 
    "setFinishedLevelsCount", 
    "setMaxProgressionStep", 
    "setNextTimeEnable", 
    "setPerformanceRisk", 
    "setShowClaimableRewards", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getFinishedLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getMaxProgressionStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getNextTimeEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getPerformanceRisk

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getShowClaimableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setFinishedLevelsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setMaxProgressionStep

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setNextTimeEnable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setPerformanceRisk

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setShowClaimableRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLESFINISHED", 
    "COMPLETED", 
    "FROZEN", 
    "INPROGRESS", 
    "INTRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl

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

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings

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

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getFinishedLevelsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getMaxProgressionStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getNextTimeEnable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getPerformanceRisk (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getShowClaimableRewards (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setFinishedLevelsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setMaxProgressionStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setNextTimeEnable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setPerformanceRisk (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setShowClaimableRewards (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.State — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:06Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 89 relationships.
