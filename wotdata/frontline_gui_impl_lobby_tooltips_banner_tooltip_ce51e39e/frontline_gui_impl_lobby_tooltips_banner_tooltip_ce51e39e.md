# frontline.gui.impl.lobby.tooltips.banner_tooltip runtime API

- Module: frontline.gui.impl.lobby.tooltips.banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:34Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.tooltips.banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AccountSettings", 
    "BannerTooltipModel", 
    "BannerTooltipView", 
    "FRONTLINE_BANNER_INTRO_CLICK_TIMESTAMP", 
    "FrontlineState", 
    "IEpicBattleMetaGameController", 
    "R", 
    "STATES_MAP", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getFrontlineState", 
    "isRomanNumberForbidden", 
    "time_utils", 
    "toRangeString", 
    "toRomanRangeString"
  ]
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings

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

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getCurLevel", 
    "getCurPoints", 
    "getEventEndDate", 
    "getEventStartDate", 
    "getMaxLevel", 
    "getMaxPoints", 
    "getRewardsCount", 
    "getState", 
    "getVehiclesLevel", 
    "setCurLevel", 
    "setCurPoints", 
    "setEventEndDate", 
    "setEventStartDate", 
    "setMaxLevel", 
    "setMaxPoints", 
    "setRewardsCount", 
    "setState", 
    "setVehiclesLevel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getCurLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getEventEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getEventStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getMaxPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getVehiclesLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setCurLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setCurPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setEventEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setEventStartDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setMaxLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setMaxPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setRewardsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setVehiclesLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BannerTooltipView__epicController", 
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

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.FRONTLINE_BANNER_INTRO_CLICK_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.FrontlineState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ANNOUNCE", 
    "FINISHED", 
    "FROZEN", 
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

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl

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

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings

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

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.getFrontlineState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.isRomanNumberForbidden

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.toRangeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.tooltips.banner_tooltip.toRomanRangeString

- Kind: function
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

- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._readSection (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._readUserSection (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings._setValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.clearCache (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.clearVersionedRules (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.completeVersionedRules (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.convert (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getBattleHints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getCounters (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getFavorites (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getFilter (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getFilterDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getFilterDefaults (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getManualData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getNewbieHints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getNotificationDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getNotifications (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getSettingsDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getUIFlag (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.isCleanPC (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.rebindKey (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setBattleHints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setCounters (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setFavorites (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setFilter (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setManualData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setNewbieHints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setNotifications (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setUIFlag (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getCurLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getCurPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getEventEndDate (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getEventStartDate (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getMaxPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getRewardsCount (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getState (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.getVehiclesLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setCurLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setCurPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setEventEndDate (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setEventStartDate (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setMaxPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setRewardsCount (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setState (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel.setVehiclesLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.BannerTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.FrontlineState — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.tooltips.banner_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:49Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 185 relationships.
