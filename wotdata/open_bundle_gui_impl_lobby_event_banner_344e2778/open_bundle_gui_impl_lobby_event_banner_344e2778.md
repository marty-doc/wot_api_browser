# open_bundle.gui.impl.lobby.event_banner runtime API

- Module: open_bundle.gui.impl.lobby.event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:01Z
- Symbols: 135
- Resources: 0

## Runtime symbols

### open_bundle.gui.impl.lobby.event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannersContainer", 
    "IEventsService", 
    "IOpenBundleController", 
    "OPEN_BUNDLE_ENTRY_POINT_ANIMATION_SHOWN", 
    "OPEN_BUNDLE_ENTRY_POINT_NAME", 
    "OpenBundleEventBanner", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "findFirst", 
    "getBannerImagesPath", 
    "getDefaultTextResource", 
    "getTextResource", 
    "isEntryPointShown", 
    "isOpenBundleEntryPointAvailable", 
    "showOpenBundleMainView", 
    "time_utils", 
    "typing"
  ]
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings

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

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

### open_bundle.gui.impl.lobby.event_banner.EventBannerState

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

### open_bundle.gui.impl.lobby.event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannerState"
}

### open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventBannerTooltip__openBundle", 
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

### open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip"
}

### open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip"
}

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer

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

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.event_banner.IEventsService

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

### open_bundle.gui.impl.lobby.event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

### open_bundle.gui.impl.lobby.event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

### open_bundle.gui.impl.lobby.event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

### open_bundle.gui.impl.lobby.event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

### open_bundle.gui.impl.lobby.event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

### open_bundle.gui.impl.lobby.event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

### open_bundle.gui.impl.lobby.event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.event_banner.OPEN_BUNDLE_ENTRY_POINT_ANIMATION_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.gui.impl.lobby.event_banner.OPEN_BUNDLE_ENTRY_POINT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_OpenBundleEventBanner__eventsService", 
    "_OpenBundleEventBanner__getState", 
    "_OpenBundleEventBanner__getText", 
    "_OpenBundleEventBanner__onUpdate", 
    "_OpenBundleEventBanner__openBundle", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerValue", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__getText

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner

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

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

### open_bundle.gui.impl.lobby.event_banner.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.event_banner.getBannerImagesPath

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.event_banner.getDefaultTextResource

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.event_banner.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.event_banner.isEntryPointShown

- Kind: function
- Signature: (bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.event_banner.isOpenBundleEntryPointAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.event_banner.showOpenBundleMainView

- Kind: function
- Signature: (bundleID)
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

- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._getValue (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._readSection (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings._setValue (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearCache (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.convert (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getCounters (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getManualData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setCounters (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setFilter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setManualData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.EventBannerState — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.EventBannerState._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.events (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IEventsService.finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IEventsService.getEntries (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IEventsService.getEntryData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IEventsService.startListening (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IEventsService.stopListening (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IEventsService.updateEntries (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.IEventsService.isAvailable (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__getState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__getText (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__onUpdate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onAppear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onClick (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onDisappear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.prepare (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.bannerState (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.borderColor (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.iconsPath (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.inProgressDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.introDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.playAppearAnim (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.timerValue (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.title (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.title (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.event_banner — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.event_banner — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:01Z | runtime_introspection | Read-only REPL inventory: 135 symbols and 129 relationships.
