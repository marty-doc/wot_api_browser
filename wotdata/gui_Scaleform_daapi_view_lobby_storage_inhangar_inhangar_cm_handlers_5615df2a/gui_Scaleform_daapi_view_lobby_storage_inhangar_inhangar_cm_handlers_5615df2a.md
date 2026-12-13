# gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:52Z
- Symbols: 270
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AccountSettings", 
    "CMLabel", 
    "CM_BUY_COLOR", 
    "ContextMenu", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITradeInController", 
    "IVehicleComparisonBasket", 
    "ItemsActionsFactory", 
    "NATION_CHANGE_VIEWED", 
    "SequenceIDGenerator", 
    "UNDEFINED_ITEM_CD", 
    "VehiclesRegularCMHandler", 
    "VehiclesRentedCMHandler", 
    "VehiclesRestoreCMHandler", 
    "_canAddToComparisonBasket", 
    "_canGoToStats", 
    "absolute_import", 
    "dependency", 
    "enoughCreditsForRestore", 
    "getTradeInVehiclesUrl", 
    "getVehicleRestoreInfo", 
    "option", 
    "shared_events", 
    "showShop"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.CMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.CM_BUY_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._makeOption

- Kind: method
- Signature: (self, label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.NATION_CHANGE_VIEWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.UNDEFINED_ITEM_CD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehiclesRegularCMHandler__canNationChange", 
    "_VehiclesRegularCMHandler__canSell", 
    "_VehiclesRegularCMHandler__canTradeOff", 
    "_VehiclesRegularCMHandler__comparisonBasket", 
    "_VehiclesRegularCMHandler__isNationChangeAvailable", 
    "_VehiclesRegularCMHandler__isReadyToTradeOff", 
    "_VehiclesRegularCMHandler__isVehicleCollectorAvailable", 
    "_VehiclesRegularCMHandler__itemsCache", 
    "_VehiclesRegularCMHandler__lobbyContext", 
    "_VehiclesRegularCMHandler__sqGen", 
    "_VehiclesRegularCMHandler__tradeInController", 
    "_getOptionCustomData", 
    "addToCompare", 
    "changeNation", 
    "exchange", 
    "goToCollection", 
    "goToStats", 
    "sell", 
    "showInHangar", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canNationChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canTradeOff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isNationChangeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isReadyToTradeOff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isVehicleCollectorAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.addToCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.changeNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.exchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.goToCollection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.goToStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.sell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.showInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehiclesRentedCMHandler__canBuy", 
    "_VehiclesRentedCMHandler__canRemove", 
    "_VehiclesRentedCMHandler__comparisonBasket", 
    "_VehiclesRentedCMHandler__epicController", 
    "_VehiclesRentedCMHandler__itemsCache", 
    "_VehiclesRentedCMHandler__sqGen", 
    "_getOptionCustomData", 
    "addToCompare", 
    "buy", 
    "goToStats", 
    "remove", 
    "showInHangar", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._VehiclesRentedCMHandler__canBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._VehiclesRentedCMHandler__canRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.addToCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.buy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.goToStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.showInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesRestoreCMHandler__canRestore", 
    "_VehiclesRestoreCMHandler__comparisonBasket", 
    "_VehiclesRestoreCMHandler__itemsCache", 
    "_VehiclesRestoreCMHandler__sqGen", 
    "_getOptionCustomData", 
    "addToCompare", 
    "goToStats", 
    "restore", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler._VehiclesRestoreCMHandler__canRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.addToCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.goToStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers._canAddToComparisonBasket

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers._canGoToStats

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.enoughCreditsForRestore

- Kind: function
- Signature: (restoreCreditsPrice, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.getTradeInVehiclesUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.getVehicleRestoreInfo

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.option

- Kind: function
- Signature: (order, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.showShop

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

- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.CMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canNationChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canTradeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isNationChangeAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isReadyToTradeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isVehicleCollectorAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.addToCompare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.changeNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.goToCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.goToStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.showInHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._VehiclesRentedCMHandler__canBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._VehiclesRentedCMHandler__canRemove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.addToCompare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.goToStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.showInHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler._VehiclesRestoreCMHandler__canRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.addToCompare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.goToStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.restore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:52Z | runtime_introspection | Read-only REPL inventory: 270 symbols and 263 relationships.
