# resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip runtime API

- Module: resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:42Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannerTooltipModel", 
    "IResourceWellController", 
    "R", 
    "RewardInfoModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "replaceNoneKwargsModel", 
    "time_utils"
  ]
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerState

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

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerState"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_EventBannerTooltip__fillEventState", 
    "_EventBannerTooltip__fillEventTime", 
    "_EventBannerTooltip__fillRewards", 
    "_EventBannerTooltip__onEventUpdated", 
    "_EventBannerTooltip__onSettingsChanged", 
    "_EventBannerTooltip__resourceWell", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__fillEventState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__fillEventTime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__fillRewards

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__onEventUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getEndDate", 
    "getRewards", 
    "getRewardsType", 
    "getStartDate", 
    "getState", 
    "setEndDate", 
    "setRewards", 
    "setStartDate", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.setStartDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getVehicleName", 
    "setVehicleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl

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

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings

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

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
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

- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerState._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getEndDate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getRewardsType (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getStartDate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.getState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.setEndDate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.setRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.setStartDate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel.setState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__fillEventState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__fillEventTime (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__fillRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__onEventUpdated (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__onSettingsChanged (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._getEvents (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.EventBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel.getVehicleName (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel.setVehicleName (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.RewardInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.tooltips.event_banner_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:42Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 81 relationships.
