# gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:28Z
- Symbols: 276
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "AccountSettings", 
    "AssignLegacyCtx", 
    "BattleSessionSetPlayerStateCtx", 
    "BattleSessionWindow", 
    "BattleSessionWindowMeta", 
    "BigWorld", 
    "CLAN_PREBATTLE_SORTING_KEY", 
    "EVENT_BUS_SCOPE", 
    "IWebController", 
    "KickPlayerCtx", 
    "MENU", 
    "OBSERVERS_BONUS_TYPES", 
    "PREBATTLE_ERRORS", 
    "PREBATTLE_MAX_OBSERVERS_IN_TEAM", 
    "PREBATTLE_PLAYERS_SORT_TYPES", 
    "PREBATTLE_PROPERTY_NAME", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_SETTING_NAME", 
    "PREBATTLE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SYSTEM_MESSAGES", 
    "SystemMessages", 
    "TOOLTIPS", 
    "_R_SORT", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "constants", 
    "dependency", 
    "events", 
    "formatters", 
    "functions", 
    "functools", 
    "getAccountDatabaseID", 
    "getPlayerID", 
    "i18n", 
    "logging", 
    "makeHtmlString", 
    "nations", 
    "prb_getters", 
    "safeCancelCallback", 
    "text_styles", 
    "time_utils", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_AssignLegacyCtx__errorString", 
    "_AssignLegacyCtx__pID", 
    "_AssignLegacyCtx__roster", 
    "getLastErrorString", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster", 
    "onResponseReceived", 
    "setErrorString"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getLastErrorString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.onResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.setErrorString

- Kind: method
- Signature: (self, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "NATION_ICON_PATH", 
    "START_TIME_SYNC_PERIOD", 
    "_BattleSessionWindow__SORTINGS_AND_KEYS", 
    "_BattleSessionWindow__cancelTimerCallback", 
    "_BattleSessionWindow__checkObserversCondition", 
    "_BattleSessionWindow__checkPlayersCondition", 
    "_BattleSessionWindow__clearSyncStartTimeCallback", 
    "_BattleSessionWindow__compareVehicleLimits", 
    "_BattleSessionWindow__doRequestToAssignMember", 
    "_BattleSessionWindow__doRequestToUnassignMember", 
    "_BattleSessionWindow__getPlayersMaxCount", 
    "_BattleSessionWindow__getUnassignedPlayerByAccID", 
    "_BattleSessionWindow__getWinnerIfDraw", 
    "_BattleSessionWindow__handleBSWindowHide", 
    "_BattleSessionWindow__handleSetPrebattleCoolDown", 
    "_BattleSessionWindow__isCurrentPlayerInAssigned", 
    "_BattleSessionWindow__makeMinMaxString", 
    "_BattleSessionWindow__setSorting", 
    "_BattleSessionWindow__setStaticData", 
    "_BattleSessionWindow__showAttackDirection", 
    "_BattleSessionWindow__showTimer", 
    "_BattleSessionWindow__syncStartTime", 
    "_BattleSessionWindow__updateCommonRequirements", 
    "_BattleSessionWindow__updateLimits", 
    "_BattleSessionWindow__webCtrl", 
    "_dispose", 
    "_getPlayerTeam", 
    "_handleCurrentVehicleChanged", 
    "_makeAccountsData", 
    "_populate", 
    "_setRosterList", 
    "_showActionErrorMessage", 
    "canKickPlayer", 
    "canMoveToAssigned", 
    "canMoveToUnassigned", 
    "canSendInvite", 
    "isLeaveBtnEnabled", 
    "isPlayerReady", 
    "isReadyBtnEnabled", 
    "onCantMoveS", 
    "onPlayerStateChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived", 
    "requestToAssignMember", 
    "requestToKickPlayer", 
    "requestToLeave", 
    "requestToReady", 
    "requestToUnassignMember", 
    "setSelectedFilter", 
    "startListening", 
    "stopListening", 
    "updateReadyBtnState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__cancelTimerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__checkObserversCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__checkPlayersCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__clearSyncStartTimeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__compareVehicleLimits

- Kind: method
- Signature: (self, levelLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__doRequestToAssignMember

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__doRequestToUnassignMember

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getPlayersMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getUnassignedPlayerByAccID

- Kind: method
- Signature: (self, accID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getWinnerIfDraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__handleBSWindowHide

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__isCurrentPlayerInAssigned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__makeMinMaxString

- Kind: method
- Signature: (self, classLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__setSorting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__setStaticData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__showAttackDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__showTimer

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__syncStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__updateCommonRequirements

- Kind: method
- Signature: (self, teamLimits, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__updateLimits

- Kind: method
- Signature: (self, teamLimits, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._getPlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._handleCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._makeAccountsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._setRosterList

- Kind: method
- Signature: (self, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._showActionErrorMessage

- Kind: method
- Signature: (self, errType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canKickPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canMoveToAssigned

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canMoveToUnassigned

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isLeaveBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isPlayerReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isReadyBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onCantMoveS

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToAssignMember

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToKickPlayer

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToUnassignMember

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.setSelectedFilter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.updateReadyBtnState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "as_setClassesLimitsS", 
    "as_setCommonLimitsS", 
    "as_setFiltersS", 
    "as_setInfoS", 
    "as_setNationsLimitsS", 
    "as_setPlayersCountTextS", 
    "as_setStartTimeS", 
    "as_setTotalPlayersCountS", 
    "as_setWinnerIfDrawS", 
    "canMoveToAssigned", 
    "canMoveToUnassigned", 
    "onCantMoveS", 
    "requestToAssignMember", 
    "requestToUnassignMember", 
    "setSelectedFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setClassesLimitsS

- Kind: method
- Signature: (self, vehicleLevels, classesLimitsAreIdentical)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setCommonLimitsS

- Kind: method
- Signature: (self, teamLevel, maxPlayers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setFiltersS

- Kind: method
- Signature: (self, data, selectedIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setInfoS

- Kind: method
- Signature: (self, isTurnamentBattle, wins, map, firstTeam, secondTeam, count, description, comment, unitLetter, vehicleLevel, teamIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setNationsLimitsS

- Kind: method
- Signature: (self, nations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setPlayersCountTextS

- Kind: method
- Signature: (self, playersCountText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setStartTimeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setTotalPlayersCountS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setWinnerIfDrawS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.canMoveToAssigned

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.canMoveToUnassigned

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.onCantMoveS

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.requestToAssignMember

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.requestToUnassignMember

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.setSelectedFilter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.CLAN_PREBATTLE_SORTING_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_KickPlayerCtx__pID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INSUFFICIENT_ROLE", 
    "INVALID_VEHICLE", 
    "OBSERVERS_LIMIT", 
    "ONSLAUGHT_ROSTER_LIMIT", 
    "PLAYERS_LIMIT", 
    "PROHIBITED_ARENA_TYPE", 
    "ROSTER_LIMIT"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_PLAYERS_SORT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BY_PLAYER_NAME", 
    "BY_STATE", 
    "BY_VEHICLE", 
    "OBSERVERS_TO_BOTTOM", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_PROPERTY_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TEAMS_POSITIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_SETTING_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_TYPE_ID", 
    "ARENA_VOIP_CHANNELS", 
    "BATTLES_LIMIT", 
    "BATTLE_TYPE", 
    "COMMENT", 
    "CREATOR", 
    "CURRENT_USER_STATUS", 
    "DEFAULT_ROSTER", 
    "DESTROY_IF_CREATOR_OUT", 
    "DIVISION", 
    "EXTRA_DATA", 
    "IS_OPENED", 
    "LIMITS", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "SWITCH_TEAMS", 
    "VEHICLE_LOCK_MODE", 
    "WINNER_IF_DRAW", 
    "WINS_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow._logger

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.getPlayerID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setClassesLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setCommonLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setFiltersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setNationsLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setPlayersCountTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setStartTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setTotalPlayersCountS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setWinnerIfDrawS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.canMoveToAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.canMoveToUnassigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.onCantMoveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.requestToAssignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.requestToUnassignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.setSelectedFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__cancelTimerCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__checkObserversCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__checkPlayersCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__clearSyncStartTimeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__compareVehicleLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__doRequestToAssignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__doRequestToUnassignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getPlayersMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getUnassignedPlayerByAccID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getWinnerIfDraw (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__handleBSWindowHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__isCurrentPlayerInAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__makeMinMaxString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__setSorting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__setStaticData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__showAttackDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__showTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__syncStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__updateCommonRequirements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__updateLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._handleCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._setRosterList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._showActionErrorMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canKickPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canMoveToAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canMoveToUnassigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isLeaveBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isReadyBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onCantMoveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToAssignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToKickPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToUnassignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.setSelectedFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.updateReadyBtnState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow — INHERITS → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_PLAYERS_SORT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_PROPERTY_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_SETTING_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → functools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → gui.prb_control.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → gui.shared.utils.functions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:28Z | runtime_introspection | Read-only REPL inventory: 276 symbols and 280 relationships.
