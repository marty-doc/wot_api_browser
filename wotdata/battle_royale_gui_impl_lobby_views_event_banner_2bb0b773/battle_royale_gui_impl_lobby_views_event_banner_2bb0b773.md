# battle_royale.gui.impl.lobby.views.event_banner runtime API

- Module: battle_royale.gui.impl.lobby.views.event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:05Z
- Symbols: 150
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "BATTLE_ROYALE_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "BannerTooltipView", 
    "BattleRoyaleEventBanner", 
    "BattleRoyaleModeState", 
    "EventBannerState", 
    "EventBannersContainer", 
    "IBattleRoyaleController", 
    "IEventsService", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getCurrentLocalServerTimestamp", 
    "isBattleRoyaleEntryPointAvailable", 
    "isKnownBattleType", 
    "selectorUtils", 
    "setBattleTypeAsUnknown"
  ]
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings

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

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

### battle_royale.gui.impl.lobby.views.event_banner.BATTLE_ROYALE_BANNER_FIRST_APPEARANCE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BannerTooltipView__battleController", 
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

### battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView"
}

### battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "NAME", 
    "_BattleRoyaleEventBanner__battleRoyaleController", 
    "_BattleRoyaleEventBanner__eventsService", 
    "_onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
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

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner._onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CeasefireAllServers", 
    "CeasefireCurrentServer", 
    "Finished", 
    "Regular", 
    "Unavailable", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.views.event_banner.EventBannerState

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

### battle_royale.gui.impl.lobby.views.event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannerState"
}

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer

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

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService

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

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

### battle_royale.gui.impl.lobby.views.event_banner.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner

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

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

### battle_royale.gui.impl.lobby.views.event_banner.getCurrentLocalServerTimestamp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.event_banner.isBattleRoyaleEntryPointAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.event_banner.isKnownBattleType

- Kind: function
- Signature: (bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.event_banner.setBattleTypeAsUnknown

- Kind: function
- Signature: (bType)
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

- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._getValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._readSection (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._setValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearCache (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.convert (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getCounters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getManualData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setCounters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setFilter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setManualData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner._onUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onAppear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onDisappear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.bannerState (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.borderColor (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.inProgressDescription (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.introDescription (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.isMode (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.playAppearAnim (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.timerValue (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleModeState — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannerState — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.EventBannerState._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.events (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IEventsService.finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IEventsService.getEntries (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IEventsService.getEntryData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IEventsService.startListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IEventsService.stopListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.IEventsService.updateEntries (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.IEventsService.isAvailable (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.title (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.event_banner — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:05Z | runtime_introspection | Read-only REPL inventory: 150 symbols and 148 relationships.
