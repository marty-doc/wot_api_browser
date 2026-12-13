# comp7_core.gui.impl.lobby.event_banner runtime API

- Module: comp7_core.gui.impl.lobby.event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:18Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "Comp7CoreEventBanner", 
    "EventBannerState", 
    "EventBannersContainer", 
    "IEventsService", 
    "StandardEventBanner", 
    "absolute_import", 
    "comp7_core_shared", 
    "dependency", 
    "getCurrentLocalServerTimestamp", 
    "int2roman", 
    "selectorUtils"
  ]
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings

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

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_Comp7CoreEventBanner__eventsService", 
    "_Comp7CoreEventBanner__onUpdate", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "_vehicleLevel", 
    "bannerState", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "isEntryPointAvailable", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._selectMode

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._selectorBattleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._vehicleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.isEntryPointAvailable

- Kind: method
- Signature: (modeCtrl=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.EventBannerState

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

### comp7_core.gui.impl.lobby.event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannerState"
}

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer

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

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

### comp7_core.gui.impl.lobby.event_banner.IEventsService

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

### comp7_core.gui.impl.lobby.event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

### comp7_core.gui.impl.lobby.event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

### comp7_core.gui.impl.lobby.event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

### comp7_core.gui.impl.lobby.event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

### comp7_core.gui.impl.lobby.event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

### comp7_core.gui.impl.lobby.event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

### comp7_core.gui.impl.lobby.event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner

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

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

### comp7_core.gui.impl.lobby.event_banner.getCurrentLocalServerTimestamp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.event_banner.int2roman

- Kind: function
- Signature: (number)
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

- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._getValue (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._readSection (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings._setValue (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearCache (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.convert (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getCounters (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getManualData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setCounters (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setFilter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setManualData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._selectMode (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.createToolTipContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onAppear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onClick (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onDisappear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.prepare (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._modeController (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._seasonStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._selectorBattleType (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._vehicleLevel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.bannerState (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.eventEndDate (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.eventStartDate (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.isMode (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.playAppearAnim (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.timerValue (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.EventBannerState — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.EventBannerState._initialize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.events (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.IEventsService.finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.IEventsService.getEntries (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.IEventsService.getEntryData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.IEventsService.startListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.IEventsService.stopListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.IEventsService.updateEntries (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.IEventsService.isAvailable (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_METHOD → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.title (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner — IMPORTS → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.event_banner — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:25Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 111 relationships.
