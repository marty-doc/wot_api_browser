# gui.Scaleform.daapi.view.lobby.manual.manual_main_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.manual.manual_main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:18Z
- Symbols: 178
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "ManualMainView", 
    "ManualMainViewMeta", 
    "ManualViewBase", 
    "RES_ICONS", 
    "_logger", 
    "absolute_import", 
    "events", 
    "logging", 
    "shared_events"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ManualMainView__onChapterClosed", 
    "_dispose", 
    "_populate", 
    "addCounter", 
    "closeView", 
    "onChapterOpenedS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase", 
    "gui.Scaleform.daapi.view.meta.ManualMainViewMeta.ManualMainViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._ManualMainView__onChapterClosed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.addCounter

- Kind: method
- Signature: (param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.onChapterOpenedS

- Kind: method
- Signature: (self, chapterIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "as_setChaptersS", 
    "as_setDescrLabelBackBtnS", 
    "as_setPageBackgroundS", 
    "as_showBackBtnS", 
    "as_showCloseBtnS", 
    "closeView", 
    "onBackButton", 
    "onChapterOpenedS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setChaptersS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setDescrLabelBackBtnS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setPageBackgroundS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_showBackBtnS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_showCloseBtnS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.onBackButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.onChapterOpenedS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BC_HANGAR_MUSIC_GUIDE_ENTER_SOUND_ID", 
    "BC_HANGAR_MUSIC_GUIDE_EXIT_SOUND_ID", 
    "SOUND_SPACE", 
    "SOUND_STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_MENU_GUIDE", 
    "_COMMON_SOUND_SPACE", 
    "_ManualViewBase__onServerSettingChanged", 
    "_close", 
    "closeView", 
    "lobbyContext", 
    "manualController"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase._ManualViewBase__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase._close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setChaptersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setDescrLabelBackBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setPageBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_showBackBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_showCloseBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.onBackButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.onChapterOpenedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._ManualMainView__onChapterClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.addCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.onChapterOpenedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView — INHERITS → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView — INHERITS → gui.Scaleform.daapi.view.meta.ManualMainViewMeta.ManualMainViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase._ManualViewBase__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase._close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:18Z | runtime_introspection | Read-only REPL inventory: 178 symbols and 181 relationships.
