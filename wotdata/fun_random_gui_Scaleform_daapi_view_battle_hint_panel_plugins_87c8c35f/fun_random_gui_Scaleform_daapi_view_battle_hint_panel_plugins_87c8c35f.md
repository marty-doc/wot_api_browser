# fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins runtime API

- Module: fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:30Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountSettings", 
    "FUN_RANDOM_HINT_SECTION", 
    "FunRandomHelpPlugin", 
    "FunRandomPreBattleHintPlugin", 
    "FunSubModesWatcher", 
    "HINTS_LEFT", 
    "HelpHintContext", 
    "HelpPlugin", 
    "HintPriority", 
    "PreBattleHintPlugin", 
    "absolute_import", 
    "hasBattleSubMode", 
    "updatePlugins"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings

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

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FUN_RANDOM_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin.isSuitable

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin.isSuitable

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HINTS_LEFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpHintContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_HINT_TIMEOUT", 
    "_HelpPlugin__callbackDelayer", 
    "_HelpPlugin__handleLoadView", 
    "_HelpPlugin__hide", 
    "_HelpPlugin__hintContext", 
    "_HelpPlugin__hintPriority", 
    "_HelpPlugin__isActive", 
    "_HelpPlugin__isInDisplayPeriod", 
    "_HelpPlugin__isShown", 
    "_HelpPlugin__isVisible", 
    "_HelpPlugin__onBattleLoading", 
    "_HelpPlugin__onHintShown", 
    "_HelpPlugin__settingKey", 
    "_HelpPlugin__settingSectionName", 
    "_HelpPlugin__settings", 
    "_HelpPlugin__showHint", 
    "_getHint", 
    "_localeRes", 
    "_sessionProvider", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__handleLoadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__onHintShown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__showHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_COMMUNICATION", 
    "DEV_MAPS", 
    "DYN_SQUAD", 
    "HELP", 
    "MAPBOX", 
    "PILLBOX", 
    "QUESTS", 
    "RADAR", 
    "RESERVES", 
    "SIEGE", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_PreBattleHintPlugin__battleComHintSettings", 
    "_PreBattleHintPlugin__callbackDelayer", 
    "_PreBattleHintPlugin__canDisplayBattleCommunicationHint", 
    "_PreBattleHintPlugin__canDisplayPersonalReservesActivationHint", 
    "_PreBattleHintPlugin__canDisplayQuestHint", 
    "_PreBattleHintPlugin__canDisplayVehicleHelpHint", 
    "_PreBattleHintPlugin__displayHint", 
    "_PreBattleHintPlugin__handleLoadView", 
    "_PreBattleHintPlugin__handlePressQuestBtn", 
    "_PreBattleHintPlugin__handleShowBtnHint", 
    "_PreBattleHintPlugin__hasVehicleHelpHint", 
    "_PreBattleHintPlugin__haveReqLevel", 
    "_PreBattleHintPlugin__helpHintSettings", 
    "_PreBattleHintPlugin__hintInQueue", 
    "_PreBattleHintPlugin__isActive", 
    "_PreBattleHintPlugin__isInDisplayPeriod", 
    "_PreBattleHintPlugin__onHintTimeCooldown", 
    "_PreBattleHintPlugin__onHintTimeOut", 
    "_PreBattleHintPlugin__onVehicleControlling", 
    "_PreBattleHintPlugin__questHintSettings", 
    "_PreBattleHintPlugin__reservesHintSettings", 
    "_PreBattleHintPlugin__updateHintCounterOnStart", 
    "_PreBattleHintPlugin__vehicleId", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "_makeHintData", 
    "isActive", 
    "isSuitable", 
    "lobbyContext", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint

- Kind: method
- Signature: (self, vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint

- Kind: method
- Signature: (self, hintType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint

- Kind: method
- Signature: (self, vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown

- Kind: method
- Signature: (self, lastHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart

- Kind: method
- Signature: (self, section, vehicle, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._makeHintData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.hasBattleSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.updatePlugins

- Kind: function
- Signature: (plugins)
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

- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin.isSuitable (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin.isSuitable (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpHintContext — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__handleLoadView (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__hide (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__onBattleLoading (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__onHintShown (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__showHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._getHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.setPeriod (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.start (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.stop (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._getHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._makeHintData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isActive (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isSuitable (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.setPeriod (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.start (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.stop (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.updateMapping (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:30Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 113 relationships.
