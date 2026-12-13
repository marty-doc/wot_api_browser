# fun_random.gui.feature.sub_systems.fun_notifications runtime API

- Module: fun_random.gui.feature.sub_systems.fun_notifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:08Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_systems.fun_notifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountSettings", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FunNewProgressionNotification", 
    "FunNewSubModesNotification", 
    "FunNotification", 
    "FunNotificationCtx", 
    "FunNotificationSubModeState", 
    "FunNotifications", 
    "FunStopSubModesNotification", 
    "FunSwitchOffSubModesNotification", 
    "FunSwitchOnSubModesNotification", 
    "FunTimersShifts", 
    "IFunRandomController", 
    "IGuiLoader", 
    "ISystemMessages", 
    "Notifiable", 
    "R", 
    "SCH_CLIENT_MSG_TYPE", 
    "SimpleNotifier", 
    "_NOTIFICATIONS_AGGREGATORS", 
    "_NOTIFICATIONS_BUILDERS", 
    "_defineSubModeState", 
    "_modeSelectorPredicate", 
    "absolute_import", 
    "dependency", 
    "ifNotificationsAllowed", 
    "ifNotificationsEnabled", 
    "skipNoSubModesAction", 
    "time_utils", 
    "typing"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings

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

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FUN_RANDOM_NOTIFICATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "buildNotifications"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_NEW_NOTIFICATION", 
    "_NEW_STATES", 
    "_PROGRESSION_NOTIFICATION", 
    "aggregateNotifications", 
    "buildNotifications", 
    "isNewProgression", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification.aggregateNotifications

- Kind: method
- Signature: (cls, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getSettingsKeys", 
    "_isNewProgression", 
    "_markProgressionAsSeen", 
    "aggregateNotifications", 
    "buildNotifications", 
    "notificationType", 
    "updateStoredSubModes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._getSettingsKeys

- Kind: method
- Signature: (cls, subModes, subModesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._isNewProgression

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._markProgressionAsSeen

- Kind: method
- Signature: (cls, progression, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.aggregateNotifications

- Kind: method
- Signature: (cls, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.updateStoredSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "isInFunRandom", 
    "newStates", 
    "progression", 
    "settings", 
    "subModes", 
    "transactions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationSubModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_FunNotifications__clearNotificationsQueue", 
    "_FunNotifications__defineSubModesStates", 
    "_FunNotifications__getNotificationsTimer", 
    "_FunNotifications__gui", 
    "_FunNotifications__isModeSelectorOpen", 
    "_FunNotifications__processNotifications", 
    "_FunNotifications__processNotificationsQueue", 
    "_FunNotifications__pushNotification", 
    "_FunNotifications__systemMessages", 
    "addToQueue", 
    "clear", 
    "fini", 
    "isNotificationsAllowed", 
    "isNotificationsEnabled", 
    "markSeenAsFrozen", 
    "pushNotification", 
    "startNotificationPushing", 
    "stopNotificationPushing", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunNotifications", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__clearNotificationsQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__defineSubModesStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__getNotificationsTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__isModeSelectorOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__processNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__processNotificationsQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__pushNotification

- Kind: method
- Signature: (notifications, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.addToQueue

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.isNotificationsAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.isNotificationsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.markSeenAsFrozen

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.pushNotification

- Kind: method
- Signature: (notifications, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.startNotificationPushing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.stopNotificationPushing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.updateSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FINISH_STATES", 
    "_PROGRESSION_NOTIFICATION", 
    "_STOP_NOTIFICATIONS", 
    "aggregateNotifications", 
    "buildNotifications", 
    "isNewProgression", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification.aggregateNotifications

- Kind: method
- Signature: (cls, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AVAILABLE_STATE", 
    "_FROZEN_STATE", 
    "buildNotifications", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AVAILABLE_STATE", 
    "buildNotifications", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification"
}

### fun_random.gui.feature.sub_systems.fun_notifications.FunTimersShifts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NOTIFICATIONS", 
    "PROGRESSION", 
    "SUB_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

### fun_random.gui.feature.sub_systems.fun_notifications.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier"
}

### fun_random.gui.feature.sub_systems.fun_notifications._defineSubModeState

- Kind: function
- Signature: (subMode, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.sub_systems.fun_notifications._modeSelectorPredicate

- Kind: function
- Signature: (view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.sub_systems.fun_notifications.ifNotificationsAllowed

- Kind: function
- Signature: (useQueue=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.sub_systems.fun_notifications.ifNotificationsEnabled

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.sub_systems.fun_notifications.skipNoSubModesAction

- Kind: function
- Signature: (method)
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

- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationSubModeState — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__clearNotificationsQueue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__defineSubModesStates (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__getNotificationsTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__isModeSelectorOpen (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__processNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__processNotificationsQueue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__pushNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.addToQueue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.isNotificationsAllowed (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.isNotificationsEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.markSeenAsFrozen (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.pushNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.startNotificationPushing (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.stopNotificationPushing (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications — INHERITS → skeletons.gui.game_control.IFunNotifications (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._getSettingsKeys (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._isNewProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._markProgressionAsSeen (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.updateStoredSubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunTimersShifts — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.entitiesFactory (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.formatters (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.layoutManager (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.resourceManager (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.scale (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.systemLocale (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.tutorial (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.uiLogger (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.windowsManager (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.pushMessage (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.proto (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.addNotificator (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.addNotificators (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_notifications — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_notifications — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:08Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 142 relationships.
