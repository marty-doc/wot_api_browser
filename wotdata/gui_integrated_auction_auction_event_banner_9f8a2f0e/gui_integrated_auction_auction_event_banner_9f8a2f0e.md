# gui.integrated_auction.auction_event_banner runtime API

- Module: gui.integrated_auction.auction_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:18Z
- Symbols: 127
- Resources: 0

## Runtime symbols

### gui.integrated_auction.auction_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AUCTION_ENTRY_POINT_NAME", 
    "AccountSettings", 
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannersContainer", 
    "IEventsService", 
    "INTEGRATED_AUCTION_FIRST_APPEARANCE_TIMESTAMP", 
    "INTEGRATED_AUCTION_INTRO_CLICK_TIMESTAMP", 
    "IntegratedAuctionEventBanner", 
    "Notifiable", 
    "R", 
    "SimpleNotifier", 
    "StandardEventBanner", 
    "backport", 
    "dependency", 
    "getIntegratedAuctionUrl", 
    "getServerUTCTime", 
    "getTimestampByStrDate", 
    "isAuctionEventBannerAvailable", 
    "showShop"
  ]
}

### gui.integrated_auction.auction_event_banner.AUCTION_ENTRY_POINT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.integrated_auction.auction_event_banner.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

### gui.integrated_auction.auction_event_banner.EventBannerState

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

### gui.integrated_auction.auction_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerState"
}

### gui.integrated_auction.auction_event_banner.EventBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_EventBannerTooltip__eventService", 
    "_EventBannerTooltip__getAuctionStart", 
    "_EventBannerTooltip__getIsAvailable", 
    "_EventBannerTooltip__getTimerValue", 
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

### gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getAuctionStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

### gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

### gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getTimerValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

### gui.integrated_auction.auction_event_banner.EventBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

### gui.integrated_auction.auction_event_banner.EventBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

### gui.integrated_auction.auction_event_banner.EventBannersContainer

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

### gui.integrated_auction.auction_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

### gui.integrated_auction.auction_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

### gui.integrated_auction.auction_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

### gui.integrated_auction.auction_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

### gui.integrated_auction.auction_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

### gui.integrated_auction.auction_event_banner.IEventsService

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

### gui.integrated_auction.auction_event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

### gui.integrated_auction.auction_event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

### gui.integrated_auction.auction_event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

### gui.integrated_auction.auction_event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

### gui.integrated_auction.auction_event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

### gui.integrated_auction.auction_event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

### gui.integrated_auction.auction_event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

### gui.integrated_auction.auction_event_banner.INTEGRATED_AUCTION_FIRST_APPEARANCE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.integrated_auction.auction_event_banner.INTEGRATED_AUCTION_INTRO_CLICK_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_IntegratedAuctionEventBanner__auctionStart", 
    "_IntegratedAuctionEventBanner__eventsService", 
    "_IntegratedAuctionEventBanner__getState", 
    "_IntegratedAuctionEventBanner__getTimeToUpdate", 
    "_IntegratedAuctionEventBanner__onUpdate", 
    "_IntegratedAuctionEventBanner__timeRemaining", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerText", 
    "timerValue"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__auctionStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getTimeToUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__timeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

### gui.integrated_auction.auction_event_banner.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.integrated_auction.auction_event_banner.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

### gui.integrated_auction.auction_event_banner.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

### gui.integrated_auction.auction_event_banner.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

### gui.integrated_auction.auction_event_banner.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

### gui.integrated_auction.auction_event_banner.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

### gui.integrated_auction.auction_event_banner.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.integrated_auction.auction_event_banner.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.SimpleNotifier"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner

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

### gui.integrated_auction.auction_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

### gui.integrated_auction.auction_event_banner.getIntegratedAuctionUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.integrated_auction.auction_event_banner.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.integrated_auction.auction_event_banner.getTimestampByStrDate

- Kind: function
- Signature: (dateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.integrated_auction.auction_event_banner.isAuctionEventBannerAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.integrated_auction.auction_event_banner.showShop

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

- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._getValue (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._readSection (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings._setValue (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.clearCache (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.convert (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getCounters (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getFilter (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getManualData (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setCounters (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setFilter (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setManualData (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.EventBannerState — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getAuctionStart (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getIsAvailable (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getTimerValue (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannerTooltip._onLoading (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.EventBannerTooltip.viewModel (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.EventBannersContainer — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.EventBannersContainer.events (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.IEventsService — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IEventsService.finalize (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IEventsService.getEntries (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IEventsService.startListening (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IEventsService.stopListening (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__auctionStart (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getState (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getTimeToUpdate (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__onUpdate (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__timeRemaining (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.createToolTipContent (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onClick (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onDisappear (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.prepare (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.bannerState (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.borderColor (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.playAppearAnim (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.timerText (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.timerValue (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.Notifiable — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.Notifiable.addNotificator (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.Notifiable.addNotificators (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.Notifiable.clearNotification (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.Notifiable.startNotification (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.Notifiable.stopNotification (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.SimpleNotifier — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_METHOD → gui.integrated_auction.auction_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.integrated_auction.auction_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.integrated_auction.auction_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:18Z | runtime_introspection | Read-only REPL inventory: 127 symbols and 121 relationships.
