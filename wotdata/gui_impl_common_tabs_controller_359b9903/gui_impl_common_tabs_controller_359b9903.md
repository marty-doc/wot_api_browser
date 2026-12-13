# gui.impl.common.tabs_controller runtime API

- Module: gui.impl.common.tabs_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:36Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### gui.impl.common.tabs_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountSettings", 
    "OPT_DEVICE_TAB_VISITED", 
    "TabsController", 
    "absolute_import", 
    "inspect", 
    "iterkeys", 
    "tabUpdateFunc"
  ]
}

### gui.impl.common.tabs_controller.AccountSettings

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

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

### gui.impl.common.tabs_controller.OPT_DEVICE_TAB_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.common.tabs_controller.TabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_autoCreating", 
    "_createViewModel", 
    "_getTabs", 
    "_tabs", 
    "createTabModels", 
    "getDefaultTab", 
    "isVisited", 
    "setVisited", 
    "tabOrderKey", 
    "tabs", 
    "updateTabModel", 
    "updateTabModels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.tabs_controller.TabsController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController.createTabModels

- Kind: method
- Signature: (self, tabsArray, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController.isVisited

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController.setVisited

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController.updateTabModel

- Kind: method
- Signature: (self, tabName, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.TabsController.updateTabModels

- Kind: method
- Signature: (self, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

### gui.impl.common.tabs_controller.iterkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.tabs_controller.tabUpdateFunc

- Kind: function
- Signature: (tabName)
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

- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.convert (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — DECLARES_METHOD → gui.impl.common.tabs_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController._createViewModel (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController._getTabs (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController.createTabModels (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController.isVisited (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController.setVisited (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController.updateTabModel (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_METHOD → gui.impl.common.tabs_controller.TabsController.updateTabModels (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController — DECLARES_PROPERTY → gui.impl.common.tabs_controller.TabsController.tabs (Runtime property descriptor)
- gui.impl.common.tabs_controller.TabsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.tabs_controller — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:38Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 68 relationships.
