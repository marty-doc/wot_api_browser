# comp7.web.web_client_api.ui.comp7_ui runtime API

- Module: comp7.web.web_client_api.ui.comp7_ui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:19Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### comp7.web.web_client_api.ui.comp7_ui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "IS_COMP7_BONS_BANNER_VISITED", 
    "NEW_SHOP_TABS", 
    "OpenComp7Mixin", 
    "W2CSchema", 
    "absolute_import", 
    "comp7_events", 
    "w2c"
  ]
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings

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

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

### comp7.web.web_client_api.ui.comp7_ui.IS_COMP7_BONS_BANNER_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.web.web_client_api.ui.comp7_ui.NEW_SHOP_TABS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "openComp7Page", 
    "setIsComp7BonsBannerVisited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin.openComp7Page

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin"
}

### comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin.setIsComp7BonsBannerVisited

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin"
}

### comp7.web.web_client_api.ui.comp7_ui.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### comp7.web.web_client_api.ui.comp7_ui.w2c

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

- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._getValue (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._readSection (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings._setValue (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearCache (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.convert (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getCounters (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilter (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getManualData (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setCounters (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setFilter (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setManualData (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin.openComp7Page (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin — DECLARES_METHOD → comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin.setIsComp7BonsBannerVisited (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.web.web_client_api.ui.comp7_ui.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- comp7.web.web_client_api.ui.comp7_ui — IMPORTS → comp7.gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:19Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 61 relationships.
