# resource_well.gui.impl.lobby.feature.event_banner runtime API

- Module: resource_well.gui.impl.lobby.feature.event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:40Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### resource_well.gui.impl.lobby.feature.event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CallbackDelayer", 
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IEventsService", 
    "IResourceWellController", 
    "PurchaseMode", 
    "R", 
    "ResourceWell", 
    "ResourceWellEventBanner", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "isBannerSettingSet", 
    "isResourceWellEventBannerAvailable", 
    "setBannerSettings", 
    "showMainWindow", 
    "time_utils"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerState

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

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerState"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip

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

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillEventState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillEventTime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillRewards

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__onEventUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

### resource_well.gui.impl.lobby.feature.event_banner.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController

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

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.event_banner.PurchaseMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWell

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "END_SHOWN", 
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "NOTIFICATIONS", 
    "SETTINGS", 
    "START_SHOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "NAME", 
    "_ResourceWellEventBanner__eventsService", 
    "_ResourceWellEventBanner__getDescriptionText", 
    "_ResourceWellEventBanner__getState", 
    "_ResourceWellEventBanner__onUpdate", 
    "_ResourceWellEventBanner__resourceWell", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__getDescriptionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

### resource_well.gui.impl.lobby.feature.event_banner.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.impl.lobby.feature.event_banner.isBannerSettingSet

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.impl.lobby.feature.event_banner.isResourceWellEventBannerAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.impl.lobby.feature.event_banner.setBannerSettings

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.impl.lobby.feature.event_banner.showMainWindow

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

- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.delayCallback (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.destroy (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.stopCallback (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannerState._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillEventState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillEventTime (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__onEventUpdated (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__onSettingsChanged (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._getEvents (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip.viewModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.events (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IEventsService.finalize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IEventsService.getEntries (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IEventsService.getEntryData (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IEventsService.startListening (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IEventsService.stopListening (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IEventsService.updateEntries (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.IEventsService.isAvailable (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__getDescriptionText (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__getState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.createToolTipContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onAppear (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onClick (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onDisappear (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.prepare (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.bannerState (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.borderColor (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.eventEndDate (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.eventStartDate (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.inProgressDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.introDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.isMode (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.playAppearAnim (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.timerValue (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWell — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.title (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.event_banner — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:40Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 102 relationships.
